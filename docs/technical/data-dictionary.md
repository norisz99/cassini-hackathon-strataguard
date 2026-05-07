# Data Dictionary

## Prototype JSON Fields

Current processed files include:

| Field | Meaning |
| --- | --- |
| `metadata.total_anomalies` | Number of pixels/points above anomaly threshold |
| `metadata.threshold` | Numeric anomaly cutoff used for filtering |
| `anomalies[].x` | Raster x coordinate |
| `anomalies[].y` | Raster y coordinate |
| `anomalies[].intensity` | Pixel/radar intensity value |

## Target StrataGuard Fields

| Field | Meaning |
| --- | --- |
| `corridor_id` | Stable corridor identifier |
| `segment_id` | Road segment identifier |
| `date` | Observation date |
| `sentinel1_anomaly_score` | Radar anomaly/deformation proxy |
| `sentinel2_moisture_score` | NDMI or moisture proxy |
| `rainfall_score` | Rainfall stress indicator |
| `flood_exposure_score` | Flood-prone exposure score |
| `freight_load_score` | Heavy vehicle stress indicator |
| `risk_score` | Final normalized risk score |
| `risk_level` | Low, Medium, Elevated, High |
| `recommended_action` | Inspect, monitor, reroute, maintain |
| `business_impact_eur` | Estimated financial exposure |

