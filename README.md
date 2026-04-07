# Southern Ocean Biodiversity – Multi-Source Data Integration

A data modeling framework and interactive knowledge graph for integrating multi-source environmental and biological datasets in the Southern Ocean, built around the [BlueAnt](https://github.com/AustralianAntarcticDivision/blueant) R package and [Copernicus Marine Service (CMEMS)](https://data.marine.copernicus.eu/) products.

## Overview

This project documents **106 data sources** across 10 categories (Biological, Sea Ice, SST, Ocean Color, Oceanographic, Topography, Altimetry, Meteorological, Reanalysis, Species Distribution Model Layers) using standardized LaTeX data models, and provides an **interactive D3.js knowledge graph** for exploring relationships between datasets.

Data catalogs currently covered:
- **BlueAnt** (99 sources) – Australian Antarctic Division data retrieval package
- **CMEMS** (7 sources) – Copernicus Marine Environment Monitoring Service

## Interactive Knowledge Graph

The knowledge graph app (`data_models/knowledge_graph_app.html`) provides:
- 3-level drill-down navigation: Categories → Subgroups → Individual Sources
- Data type encoding via in-node icons (gridded, imagery, in-situ, vector, ancillary)
- Filter by data catalog (All / BlueAnt / CMEMS)
- Collapsible metadata panels with LaTeX-rendered documentation
- Force-directed layout with drag-to-pin and reset

### Live Demo

🌐 **[View the Interactive Knowledge Graph](https://YOUR_USERNAME.github.io/YOUR_REPO_NAME/)**

The knowledge graph is automatically deployed via GitHub Pages. Replace `YOUR_USERNAME` and `YOUR_REPO_NAME` with your actual GitHub username and repository name.

### Running locally

```bash
cd data_models
python3 -m http.server 8000
```

Then open http://localhost:8000/knowledge_graph_app.html in your browser.

> A local HTTP server is required because the app fetches `.tex` and `.json` files at runtime.

## Data Model Structure

Each data source is documented in a LaTeX file with standardized sections:

1. **Dataset Identification** – name, provider, DOI, license
2. **Metadata** – citation, contact, version
3. **Description** – summary, collection method, purpose
4. **Temporal Coverage** – date range, frequency, update lag
5. **Spatial Coverage** – region, resolution, coordinate system
6. **Data Structure** – format, variables, dimensions
7. **Data Quality** – QA/QC, known limitations
8. **Related Datasets** – links to complementary sources
9. **Data Access** – URLs, download methods

## Requirements

- **R** (≥ 4.0) with `blueant`, `bowerbird` packages for data retrieval scripts
- **Python 3** for documentation generation and local HTTP server
- A modern browser for the knowledge graph app

## License

This project is for academic research purposes. Individual datasets retain their original licenses as documented in each LaTeX file.
