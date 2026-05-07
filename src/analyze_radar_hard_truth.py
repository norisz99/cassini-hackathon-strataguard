import tifffile
import numpy as np
import json
import os

def analyze_radar_hard_truth():
    file_name = 'radar_data.tif'
    
    # Ellenőrizzük, létezik-e egyáltalán a fájl
    if not os.path.exists(file_name):
        print(f"HIBA: A '{file_name}' nem található a mappában!")
        return

    print(f"Feldolgozás alatt: {file_name}")
    
    try:
        # Ez a sor a valódi teszt. Ha nem kép, itt megáll a tudomány.
        data = tifffile.imread(file_name)
    except Exception as e:
        print(f"HIBA: A fájl nem olvasható TIFF-ként. Hibaüzenet: {e}")
        return

    # Ha idáig eljutott, az adat Valódi. Nézzük meg a tartalmát:
    if np.all(data == 0):
        print("FIGYELEM: A fájl beolvasható, de CSAK NULLÁKAT tartalmaz. (Üres adat)")
        return

    # Valódi statisztika a valódi pixelekből
    mean_val = np.mean(data)
    max_val = np.max(data)
    std_val = np.std(data)

    print(f"Sikeres beolvasás! Adat tartomány: {np.min(data):.4f} - {max_val:.4f}")
    
    # Kiszűrjük a gyanús pontokat
    threshold = mean_val + (2 * std_val)
    anomalies = np.where(data > threshold)
    
    found_count = len(anomalies[0])
    print(f"Talált anomáliák száma: {found_count}")

    # Mentés csak akkor, ha van mit
    if found_count > 0:
        results = []
        for y, x in zip(anomalies[0], anomalies[1]):
            results.append({
                "x": int(x),
                "y": int(y),
                "val": float(data[y, x])
            })
        
        with open("processed_leaks.json", "w") as f:
            json.dump(results, f)
        print("Eredmények elmentve a processed_leaks.json fájlba.")
    else:
        print("Nem találtam a küszöbérték feletti pontot a jelenlegi adathalmazban.")

if __name__ == "__main__":
    analyze_radar_hard_truth()