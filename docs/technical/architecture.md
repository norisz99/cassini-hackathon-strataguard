# Technical Architecture

## System Goal

Create a decision layer over satellite and contextual infrastructure data. The system should not stop at a deformation or moisture map; it should rank road segments by operational risk and explain why.

## High-level Flow

```text
Satellite and context data
        |
        v
Data ingestion and normalization
        |
        v
Feature extraction
        |
        v
Segment-level risk scoring
        |
        v
Dashboard, reports, alerts, API
```

## Architecture Layers

### 1. Data Sources

- Sentinel-1 GRD/SAR signal for radar-based monitoring
- Sentinel-2 L2A for NDMI and land-surface context
- rainfall and flood context data
- road network and corridor geometry
- heavy-truck/freight exposure data
- optional field inspection/GNSS validation data

### 2. Cloud Platform

The public website describes the platform layer as supporting:

- automated pipelines
- scalable storage
- API services
- event-driven ingestion

### 3. Processing Layer

Processing should calculate:

- radar backscatter/anomaly indicators
- moisture or flood-related indicators
- ground deformation signals where InSAR processing is available
- rainfall-road vulnerability features
- heavy-truck stress/load exposure
- normalized per-segment risk indicators

### 4. Decision Intelligence

Outputs should be operational and explainable:

- risk score per road segment
- route alerts
- maintenance priority list
- insurance exposure
- business impact

## Current Prototype Implementation

The current local implementation is Python-based:

- `requests` for Copernicus API calls
- `tifffile` for TIFF loading
- `numpy` for mean/std threshold analysis
- JSON output for anomaly/risk summaries

## Recommended Next Refactor

Move toward this layout:

```text
src/
|-- auth.py
|-- copernicus_client.py
|-- corridor.py
|-- indicators.py
|-- scoring.py
|-- report.py
`-- cli.py
```

This separates credential handling, data acquisition, geospatial domain logic, scoring, and output generation.

