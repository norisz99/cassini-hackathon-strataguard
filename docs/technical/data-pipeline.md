# Data Pipeline

## Current Pipeline

### 1. Authentication

`test_auth.py` requests an access token from the Copernicus Data Space Ecosystem OAuth endpoint and writes it to `token.txt`.

Current issue: `CLIENT_SECRET` is hardcoded in the file. This should be moved to `.env` or an encrypted secret store.

### 2. Data Fetch

`fetch_data.py` asks for:

- latitude
- longitude
- target date

It creates a bounding box around the coordinate and queries the Copernicus Process API.

Current satellite requests:

- Sentinel-1 GRD with VV band output as FLOAT32 TIFF
- Sentinel-2 L2A NDMI visualization using B8A and B11

### 3. Local Analysis

`analyze.py` loads a TIFF, calculates:

- mean
- standard deviation
- threshold: `mean + 2 * std`
- anomaly pixel count
- percentage-based flood/risk index

The output is written as JSON.

## Current Data Files

- `radar_data.tif`
- `radar_data_A1.tif`
- `radar_data_H8.tif`
- `processed_leaks.json`
- `processed_leaks_A1.json`
- `processed_leaks_H8.json`

The `processed_leaks` filename is misleading for the final StrataGuard project. Suggested rename:

- `processed_anomalies.json`
- `processed_anomalies_A1.json`
- `processed_anomalies_H8.json`

## Target Pipeline

```text
1. Define corridor geometry
2. Split corridor into road segments
3. Fetch Sentinel and weather/rainfall data for each segment/date window
4. Extract indicators per segment
5. Normalize indicators into 0-100 risk scores
6. Generate explainable risk reasons
7. Export dashboard JSON and report artifacts
```

## Candidate Risk Formula

Initial explainable score:

```text
risk_score =
  0.30 * deformation_score +
  0.25 * rainfall_score +
  0.20 * flood_exposure_score +
  0.15 * freight_load_score +
  0.10 * maintenance_criticality_score
```

This is a starting point only. It should be calibrated against historical road disruption, inspection, or maintenance data.

