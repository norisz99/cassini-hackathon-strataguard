import tifffile
import numpy as np
import json
import os

def analyze_yield():
    print("--- YieldGuard: Historical Analysis ---")
    sector = input("Szektor: ").upper().strip()
    date_tag = input("Dátum (YYYYMMDD, pl. 20250520): ").strip()
    
    file_name = f'radar_{sector}_{date_tag}.tif'
    if not os.path.exists(file_name):
        print(f"❌ Nincs meg a fájl: {file_name}")
        return

    data = tifffile.imread(file_name)
    mean_val, std_val = np.mean(data), np.std(data)
    threshold = mean_val + (2 * std_val)
    
    y_coords, x_coords = np.where(data > threshold)
    flooded_percentage = (len(y_coords) / (data.shape[0] * data.shape[1])) * 100
    
    output = {
        "metadata": {
            "project": "YieldGuard",
            "sector": sector,
            "date": date_tag,
            "analysis_type": "Historical Baseline"
        },
        "results": {
            "moisture_avg": float(mean_val),
            "flood_index": round(flooded_percentage, 2),
            "risk_level": "High" if flooded_percentage > 10 else "Normal"
        }
    }

    output_json = f"analysis_{sector}_{date_tag}.json"
    with open(output_json, "w") as f:
        json.dump(output, f, indent=2)
    print(f"✅ Elemzés kész: {output_json}")

if __name__ == "__main__":
    analyze_yield()