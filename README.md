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

### Running locally

```bash
cd data_models
python3 -m http.server 8000
```

Then open http://localhost:8000/knowledge_graph_app.html in your browser.

> A local HTTP server is required because the app fetches `.tex` and `.json` files at runtime.

## Project Structure

```
├── README.md                       # This file
├── CLAUDE.md                       # Project context for AI assistants
├── .gitignore
├── 0.Download_SO-CPR_data.R        # Download SO-CPR dataset via BlueAnt
├── 1.Annotate_taxons.R             # Taxonomic annotation
├── 2.Indices_calculation.R         # Biodiversity indices
├── 3.Network_analysis.R            # Co-occurrence network analysis
├── 4.Sampled segments.R            # Sampling effort analysis
├── process_blueant_sources.R       # Extract metadata from BlueAnt sources
├── generate_latex_docs.py          # Auto-generate LaTeX documentation
├── create_knowledge_graph.py       # Build knowledge graph JSON
├── visualize_knowledge_graph.R     # R-based graph visualization
├── data_models/
│   ├── knowledge_graph_app.html    # Interactive D3.js knowledge graph
│   ├── blueant_all_sources.json    # All 106 sources with metadata
│   ├── knowledge_graph.json        # Graph structure for R visualization
│   ├── SO-CPR.tex                  # Detailed SO-CPR data model (template)
│   ├── SO-CPR.yaml                 # SO-CPR YAML data model
│   ├── *.tex                       # LaTeX documentation per source (~106 files)
│   ├── DATA_LINKAGE_FRAMEWORK.md   # Cross-dataset linkage strategy
│   ├── GLOSSARY.md                 # Terms and definitions
│   └── README.md                   # Data models index
└── SO-CPR_RawData_BlueAnt/         # Downloaded data (gitignored)
```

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
