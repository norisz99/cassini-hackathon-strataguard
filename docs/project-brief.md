# Project Brief - StrataGuard

## One-liner

StrataGuard turns Copernicus satellite signals into freight corridor resilience intelligence for road authorities, logistics operators, insurers, and infrastructure owners.

## Problem

Critical road corridors are increasingly exposed to water-related stress: intense rainfall, flooding, ground deformation, erosion, and repeated heavy-truck loads. Traditional monitoring often detects deformation or damage after the risk is already visible, while operational teams need earlier decisions:

- Which road segment should be inspected first?
- Which freight route is exposed during or after rainfall?
- Where is maintenance most urgent?
- What is the expected disruption or insurance exposure?

## Solution

StrataGuard combines Earth observation, weather/rainfall context, freight exposure, and infrastructure data into a segment-level risk intelligence layer.

The public website describes the product as "Freight Corridor Resilience Intelligence" and highlights these outputs:

- risk score per road segment
- route alerts
- maintenance priority list
- insurance exposure
- business impact estimation

The TAIKAI project page identifies the team/project as `ObudAI Orbiters` and describes the concept as a solution for managing road infrastructure and optimizing maintenance.

## EU Space Connection

The project is aligned with the CASSINI Space for Water theme, especially disaster risk monitoring and infrastructure resilience under water-driven hazards.

Relevant EU space assets and data streams:

- Copernicus Sentinel-1 SAR for radar backscatter and deformation-related monitoring
- Copernicus Sentinel-2 for NDMI/moisture and visible land-surface indicators
- Copernicus Data Space Ecosystem Process API for satellite data retrieval
- Optional Galileo/GNSS positioning for field validation, road asset tagging, and inspection logs

## Target Users

- road infrastructure operators
- public road authorities
- freight and logistics operators
- insurance and reinsurance analysts
- municipalities and disaster risk teams
- engineering and maintenance contractors

## MVP Scope

The current MVP should focus on one corridor and one repeatable analysis workflow:

- pilot corridor: M1 Budapest to Bicske, as shown on the current public demo site
- ingest Sentinel-1/Sentinel-2 data for selected coordinates and date window
- calculate anomaly/risk indicators
- produce JSON results for dashboard or report use
- document the decision logic and assumptions

## Current Local Prototype

The local code currently includes:

- `test_auth.py`: retrieves Copernicus Data Space access token
- `fetch_data.py`: fetches Sentinel-1 and Sentinel-2 imagery around a user-selected coordinate/date
- `analyze.py`: reads a TIFF and calculates basic threshold-based anomaly/flood index values
- `processed_leaks*.json`: existing anomaly output datasets
- `radar_data*.tif`: local radar input rasters

## Known Gap

The local code still uses the old name `YieldGuard` and agriculture-oriented wording. It should be renamed and adapted to `StrataGuard`, freight corridors, road segment scoring, and infrastructure risk terminology.

