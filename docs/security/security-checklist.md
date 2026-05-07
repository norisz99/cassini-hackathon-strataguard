# Security Checklist

## Do Not Publish As-is

This workspace currently contains secret material and generated tokens. Before sharing or committing publicly:

- rotate the Copernicus client secret
- delete or encrypt `token.txt`
- move credentials out of `test_auth.py`
- add `.env` to `.gitignore`
- add `token.txt` to `.gitignore`
- confirm generated JSON does not contain private personal or client data

## Current Sensitive Files

| File | Risk | Recommended action |
| --- | --- | --- |
| `token.txt` | Bearer token material | delete, regenerate as needed, or store encrypted |
| `test_auth.py` | hardcoded client secret | move to `.env` |
| `processed_leaks*.json` | unclear naming and data provenance | rename and verify contents |

## Recommended Secret Handling

Use environment variables:

```text
CDSE_CLIENT_ID=...
CDSE_CLIENT_SECRET=...
CDSE_TOKEN_FILE=config/token.txt
```

Use a local `.env` file for development and never commit it.

## Minimum `.gitignore`

```text
.env
token.txt
config/token.txt
*.tif
*.tiff
__pycache__/
.venv/
node_modules/
build/
dist/
```

