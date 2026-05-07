import requests
import os
import math
from datetime import datetime, timedelta

def get_agri_bbox(lat, lon, buffer_km=1.0):
    """Precíz Bounding Box generálása a megadott GPS pont köré."""
    lat_offset = buffer_km / 111.32
    lon_offset = buffer_km / (111.32 * math.cos(math.radians(lat)))
    
    min_lon = lon - lon_offset
    max_lon = lon + lon_offset
    min_lat = lat - lat_offset
    max_lat = lat + lat_offset
    
    return [round(min_lon, 4), round(min_lat, 4), round(max_lon, 4), round(max_lat, 4)]

print("--- YieldGuard: Multi-Sensor Data Fetcher (S1 & S2) ---")
try:
    target_lat = float(input("Szélesség (Lat) - pl. 47.65: "))
    target_lon = float(input("Hosszúság (Lon) - pl. 21.50: "))
    target_date_str = input("Céldátum (YYYY-MM-DD, pl. 2025-04-15): ")
    
    target_date = datetime.strptime(target_date_str, "%Y-%m-%d")
    # 7 napos ablak az adatok megtalálásához
    time_from = (target_date - timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%SZ")
    time_to = (target_date + timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
    date_tag = target_date.strftime("%Y%m%d")
except ValueError:
    print("❌ Hibás formátum!")
    exit()

bbox = get_agri_bbox(target_lat, target_lon, buffer_km=1.0)
file_prefix = f"{target_lat}_{target_lon}_{date_tag}"

if not os.path.exists("token.txt"):
    print("❌ HIBA: token.txt hiányzik!")
    exit()

with open("token.txt", "r") as f:
    access_token = f.read().strip()

url = "https://sh.dataspace.copernicus.eu/api/v1/process"
headers = {"Authorization": f"Bearer {access_token}", "Accept": "image/tiff"}

# --- 1. SENTINEL-1 RADAR (Mérnöki adatokhoz) ---
payload_s1 = {
    "input": {
        "bounds": {"bbox": bbox, "properties": {"crs": "http://www.opengis.net/def/crs/OGC/1.3/CRS84"}},
        "data": [{"type": "sentinel-1-grd", "dataFilter": {"timeRange": {"from": time_from, "to": time_to}}}]
    },
    "output": {"width": 512, "height": 512, "responses": [{"identifier": "default", "format": {"type": "image/tiff"}}]},
    "evalscript": "//VERSION=3\nfunction setup() { return { input: [\"VV\"], output: { bands: 1, sampleType: \"FLOAT32\" } }; }\nfunction evaluatePixel(sample) { return [sample.VV]; }"
}

print(f"Lekérés indítása: {target_lat}, {target_lon} | {date_tag}")
print("1. Sentinel-1 Radar letöltése...")
res_s1 = requests.post(url, headers=headers, json=payload_s1)
if res_s1.status_code == 200 and len(res_s1.content) > 1000:
    s1_name = f"radar_{file_prefix}.tif"
    with open(s1_name, "wb") as f:
        f.write(res_s1.content)
    print(f"✅ Radar mentve: {s1_name}")
else:
    print("⚠️ S1 hiba vagy nincs adat.")

# --- 2. SENTINEL-2 NDMI (Vizuális talajnedvesség térkép) ---
payload_s2 = {
    "input": {
        "bounds": {"bbox": bbox, "properties": {"crs": "http://www.opengis.net/def/crs/OGC/1.3/CRS84"}},
        "data": [{"type": "sentinel-2-l2a", "dataFilter": {"timeRange": {"from": time_from, "to": time_to}}}]
    },
    "output": {"width": 512, "height": 512, "responses": [{"identifier": "default", "format": {"type": "image/tiff"}}]},
    "evalscript": """
        //VERSION=3
        const moistureRamps = [
            [-0.8, 0x800000], [-0.24, 0xff0000], [-0.032, 0xffff00],
            [0.032, 0x00ffff], [0.24, 0x0000ff], [0.8, 0x000080]
        ];
        const viz = new ColorRampVisualizer(moistureRamps);
        function setup() {
            return { input: ["B8A", "B11", "dataMask"], output: { bands: 4 } };
        }
        function evaluatePixel(samples) {
            let val = index(samples.B8A, samples.B11);
            let imgVals = viz.process(val);
            return imgVals.concat(samples.dataMask);
        }
    """
}

print("2. Sentinel-2 NDMI térkép letöltése...")
res_s2 = requests.post(url, headers=headers, json=payload_s2)
if res_s2.status_code == 200 and len(res_s2.content) > 1000:
    s2_name = f"ndmi_{file_prefix}.tif"
    with open(s2_name, "wb") as f:
        f.write(res_s2.content)
    print(f"✅ NDMI térkép mentve: {s2_name}")
else:
    print("⚠️ S2 hiba (valószínűleg túl sok a felhő az adott napon).")