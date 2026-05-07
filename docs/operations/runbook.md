# Runbook

## Prerequisites

Recommended Python packages:

```text
requests
numpy
tifffile
```

Optional packages for the next version:

```text
python-dotenv
geopandas
rasterio
shapely
pandas
```

## Current Prototype Commands

Run from the project root:

```powershell
python test_auth.py
python fetch_data.py
python analyze.py
```

## Current Behavior

`test_auth.py`

- authenticates against Copernicus Data Space Ecosystem
- writes access token to `token.txt`

`fetch_data.py`

- asks for latitude, longitude, and target date
- downloads Sentinel-1 and Sentinel-2 data from the Copernicus Process API
- writes local TIFF files

`analyze.py`

- asks for sector and date tag
- loads a matching radar TIFF
- calculates threshold-based anomaly/flood index values
- writes JSON output

## Known Issues

- secrets are currently hardcoded in `test_auth.py`
- script names and prompts still use old YieldGuard/agriculture terminology
- file naming is not yet aligned with corridor/segment workflows
- scripts rely on current working directory assumptions

## Next Stable Command Target

```powershell
python -m src.cli fetch --corridor M1_BUDAPEST_BICSKE --date 2026-04-23
python -m src.cli analyze --corridor M1_BUDAPEST_BICSKE --date 2026-04-23
python -m src.cli report --corridor M1_BUDAPEST_BICSKE --date 2026-04-23
```

