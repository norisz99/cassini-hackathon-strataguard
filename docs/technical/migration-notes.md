# Migration Notes

## Current Naming Mismatch

The public project is:

- team/project page: `ObudAI Orbiters`
- product: `StrataGuard`
- theme: freight corridor resilience intelligence

The local scripts still use:

- `YieldGuard`
- agriculture/field wording
- `processed_leaks` filenames

## Recommended Rename Plan

| Current | Target |
| --- | --- |
| `YieldGuard` | `StrataGuard` |
| `analyze_yield()` | `analyze_corridor_risk()` |
| `radar_{sector}_{date}.tif` | `radar_{corridor}_{segment}_{date}.tif` |
| `processed_leaks*.json` | `processed_anomalies*.json` |
| `flood_index` | `risk_index` or `water_stress_index` |
| `sector` | `corridor_segment` |

## Refactor Priorities

1. Move secrets out of code.
2. Rename user-facing strings to StrataGuard terminology.
3. Make all file paths relative to the script directory or project root.
4. Add `.env.example` and structured config.
5. Add repeatable CLI commands.
6. Add sample output files that contain no private tokens.

