# TAIKAI Submission Draft

## Project Name

ObudAI Orbiters - StrataGuard

## Short Description

StrataGuard is a Sentinel-based decision intelligence platform for freight corridor resilience. It predicts road segment vulnerability under rainfall, flooding, ground deformation, and heavy-truck exposure, then translates that risk into maintenance priorities, route alerts, business impact, and insurance exposure.

## Challenge Fit

StrataGuard fits the CASSINI Space for Water theme by addressing water-driven infrastructure disruption. Heavy rainfall, flood exposure, soil saturation, and deformation can weaken transport corridors and create cascading disruption for logistics, public services, and emergency response.

## EU Space Technologies

- Copernicus Sentinel-1 for radar-based monitoring and deformation-related signals
- Copernicus Sentinel-2 for moisture and land-surface indicators
- Copernicus Data Space Ecosystem for satellite data access
- Optional Galileo/GNSS for field validation and inspection logging

## Users

- road authorities
- infrastructure operators
- logistics and freight companies
- insurers and reinsurers
- disaster risk and municipal resilience teams

## Core Features

- segment-level risk score
- rainfall and flood stress context
- satellite anomaly detection
- route alerting
- maintenance priority ranking
- disruption and business impact estimation
- insurance exposure intelligence

## Prototype

The current prototype includes Python scripts for:

- Copernicus authentication
- Sentinel-1/Sentinel-2 data retrieval
- TIFF-based anomaly analysis
- JSON result generation

The public demo website presents the target user experience and product positioning.

## Impact

StrataGuard supports earlier intervention and better maintenance allocation. Instead of waiting for visible road damage or relying only on engineering reports, operators can prioritize inspections and route decisions using satellite-derived risk signals.

