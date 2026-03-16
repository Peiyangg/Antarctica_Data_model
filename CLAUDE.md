# Project Context: Multi-Source Data Integration for Southern Ocean Research

## Big Picture

We are building a **data modeling framework** for understanding and integrating multiple data sources related to Southern Ocean research. The ultimate goal is to create an **interactive knowledge graph visualization** where users can:

1. Explore different data sources and their characteristics
2. Understand how data sources can be linked together
3. Navigate through hierarchical information (collapsible menu-style interface)
4. Identify data gaps and integration opportunities

## Current Status

### Completed
- ✅ Downloaded SO-CPR (Southern Ocean Continuous Plankton Recorder) dataset
- ✅ Analyzed data structure and features
- ✅ Created comprehensive data model template for SO-CPR
- ✅ Identified linkage keys for multi-source integration
- ✅ **Generated LaTeX documentation for all 99 BlueAnt data sources**
- ✅ **Added 7 CMEMS data sources** with LaTeX documentation (106 total)
- ✅ Created streamlined YAML data model for SO-CPR
- ✅ Created Python automation script for documentation generation
- ✅ **Built interactive D3.js knowledge graph** (`data_models/knowledge_graph_app.html`)
- ✅ Catalog filter (All / BlueAnt / CMEMS) with dynamic counts
- ✅ 3-level drill-down: Categories → Subgroups → Individual Sources
- ✅ Data-type icons, collapsible metadata panels, force layout with drag-to-pin

### SO-CPR Dataset Summary
- **Dataset ID**: AADC-00099
- **Type**: In-situ biological observations (zooplankton)
- **Coverage**: 1991-2023, Southern Ocean circumpolar
- **Size**: 56,300 segments × 311 variables
- **Structure**: Hierarchical (Tow → Segment)
- **Key Features**: 294 species/taxa, environmental variables, spatial-temporal metadata

## Data Model Framework

### Core Components

Our data model template includes these key sections (designed for future collapsible menu visualization):

```
📊 DATASET
├── 📋 METADATA (collapsible)
│   ├── Title, Provider, DOI, License
│   └── Citation, Contact
│
├── 📝 DESCRIPTION (collapsible)
│   ├── Summary
│   ├── Collection Method
│   ├── Sampling Design
│   └── Ongoing Status
│
├── 🔗 DATA ACCESS (collapsible)
│   ├── URLs (primary + alternatives)
│   └── Download Methods (API, Manual)
│
├── ⏰ TEMPORAL COVERAGE (collapsible)
│   ├── Date Range
│   ├── Update Frequency
│   └── Update Lag
│
├── 🗺️ SPATIAL COVERAGE (collapsible)
│   ├── Region/Extent
│   ├── Coordinate System
│   └── Resolution
│
├── 🏗️ DATA STRUCTURE (collapsible)
│   ├── Format & Size
│   ├── Hierarchical Structure
│   └── Column Groups
│       ├── Identifiers
│       ├── Temporal
│       ├── Spatial
│       ├── Environmental
│       └── Variables (Species, etc.)
│
├── 📊 SAMPLING EFFORT (collapsible)
│   ├── Sample counts
│   └── Distribution statistics
│
├── ✅ DATA QUALITY (collapsible)
│   ├── QA/QC procedures
│   └── Known Issues
│
├── 🔑 LINKAGE KEYS (collapsible) ⭐
│   ├── Temporal keys
│   ├── Spatial keys
│   ├── Taxonomic keys
│   └── Environmental keys
│
├── 🌐 INTEROPERABILITY (collapsible)
│   ├── Standards (Darwin Core, etc.)
│   └── Linked Databases
│
└── 🔗 POTENTIAL LINKAGES (collapsible) ⭐
    ├── Climate/Ocean Data
    ├── Other Biological Data
    └── Environmental Context
```

### Key Innovation: Linkage-Centric Design

The framework emphasizes **how to connect datasets** through:

1. **Linkage Keys** - Explicit specification of temporal, spatial, taxonomic, and environmental keys
2. **Potential Linkages** - Concrete examples of compatible data sources
3. **Interoperability** - Standards and existing linked databases

## Multi-Source Integration Strategy

### Linkage Dimensions

We've identified 4 primary dimensions for linking datasets:

1. **Temporal**: timestamp, year, month, season, day_of_year
2. **Spatial**: latitude, longitude, depth, region, grid_cell
3. **Taxonomic**: species_name, standardized_IDs (WoRMS, GBIF)
4. **Methodological**: sampling_method, sample_unit, measurement_type

### Dataset Registry Concept

For managing multiple sources, we'll maintain a registry:

```yaml
DATASET_REGISTRY:
  - dataset_id: unique_identifier
    type: data_category (in-situ, satellite, model, etc.)
    linkage_keys: [list of available keys]
    temporal_resolution: scale
    spatial_resolution: scale
    status: active/completed/planned
```

## Next Steps

### Immediate Priorities
1. ✅ ~~Create **reusable template** for documenting new data sources~~ (Python script created)
2. ✅ ~~Document **additional data sources**~~ (99 LaTeX docs generated)
3. Build **dataset registry** with linkage matrix
4. Design **knowledge graph schema** for visualization
5. **Select priority datasets** for detailed modeling (beyond SO-CPR)
6. **Test LaTeX compilation** and review documentation quality

### Future Development
1. **Interactive Visualization**
   - Collapsible/expandable menus for each section
   - Visual linkage connections between datasets
   - Filterable by region, time, data type
   - Gap analysis visualization

2. **Integration Tools**
   - Automated spatial-temporal matching
   - Taxonomic harmonization (WoRMS/GBIF APIs)
   - Grid-based aggregation utilities
   - Quality flags and uncertainty tracking

3. **Use Case Examples**
   - Multi-source species distribution models
   - Climate change impact assessments
   - Ecosystem model validation
   - Data gap identification

## Design Principles

### For Knowledge Graph Visualization
- **Hierarchical Organization**: Top-level categories with nested details
- **Collapsible Content**: Users control information density
- **Visual Linkages**: Show connections between datasets graphically
- **Metadata-First**: Essential info visible, details on-demand
- **Search & Filter**: Quick navigation to relevant datasets

### For Data Model
- **Standardized Structure**: Same sections across all data sources
- **Explicit Linkages**: Clear specification of how to connect data
- **Quality Transparency**: Known issues documented upfront
- **Integration-Ready**: Preprocessing recommendations included
- **Living Document**: Version tracking and update history

## File Organization

```
Project Root/
├── CLAUDE.md (this file)
├── 0.Download_SO-CPR_data.R
├── SO-CPR_raw_download.txt (37 MB)
├── generate_latex_docs.py (automation script)
├── process_blueant_sources.R (metadata extraction)
├── data_models/
│   ├── README.md (index of all sources)
│   ├── SO-CPR.yaml (detailed data model)
│   ├── SO-CPR.tex (detailed LaTeX doc)
│   ├── *.tex (98 LaTeX docs for other sources)
│   ├── template.yaml (to be created)
│   └── dataset_registry.yaml (to be created)
└── SO-CPR_RawData_BlueAnt/ (downloaded data)
```

## Technical Notes

### SO-CPR Specific Considerations
- **Taxonomic Issue**: Mixed taxonomic levels (species, genus, family, life stages) - requires standardization for cross-dataset comparison
- **Spatial Bias**: Higher sampling in Australian sector - consider when integrating circumpolar data
- **Temporal Gaps**: Opportunistic sampling creates irregular temporal coverage
- **Update Lag**: ~1-2 years between sample collection and publication

### Example Linkage Use Cases

1. **SO-CPR + Satellite SST**
   - Link via: Latitude, Longitude, Date
   - Purpose: Relate zooplankton abundance to temperature
   - Resolution matching: Aggregate CPR segments to daily/4km grids

2. **SO-CPR + GBIF/OBIS**
   - Link via: Species names → WoRMS AphiaID
   - Purpose: Integrate with global biodiversity records
   - Challenge: Taxonomic harmonization needed

3. **SO-CPR + Ocean Models**
   - Link via: Lat/Lon/Date → nearest model grid cell
   - Purpose: Compare observations with model predictions
   - Variables: Salinity, Temperature, Chlorophyll

## References

- **SO-CPR Data Portal**: https://data.aad.gov.au/metadata/records/AADC-00099
- **GBIF Entry**: https://www.gbif.org/dataset/82ea2cf6-f762-11e1-a439-00145eb45e9a
- **OBIS Entry**: https://obis.org/dataset/d69a1913-4536-4e23-ae6b-911c6359cc61
- **SCAR SO-CPR**: https://scar.org/science/life/so-cpr

## Contact

- **SO-CPR Team**: socpr@aad.gov.au
- **Data Citation**: Kitchener, J. and Hosie, G. (2024) Southern Ocean Continuous Plankton Recorder Zooplankton Records, Ver. 12, DOI: 10.26179/r7sm-9y85

---

## BlueAnt Data Sources Documentation (Completed)

### Approach
Instead of downloading all 99 datasets (which would require TBs of storage), we:
1. **Extracted metadata** from BlueAnt package definitions
2. **Generated LaTeX documentation** for each source (metadata-only)
3. **Created automation scripts** for reproducibility
4. **Saved storage** - only ~200 KB for all 99 docs vs. TBs for actual data

### Coverage
- **Total Sources**: 106 across 10 categories (99 BlueAnt + 7 CMEMS)
- **Categories**: Biological, Sea Ice, SST, Ocean Color, Topography, Oceanographic, Altimetry, Meteorological, Reanalysis, SDM
- **Output Format**: LaTeX (.tex) - viewable in VS Code or compilable to PDF
- **Detailed Model**: SO-CPR has full YAML + LaTeX documentation as template

### Workflow
```python
For each BlueAnt source:
  1. Extract metadata (without downloading data)
  2. Generate LaTeX document with standard structure
  3. Save to data_models/ directory
  # No actual data download - storage efficient!
```

### Files Generated
- `data_models/SO-CPR.yaml` - Full detailed data model
- `data_models/SO-CPR.tex` - Full detailed LaTeX doc
- `data_models/*.tex` - 98 metadata-only LaTeX docs
- `data_models/README.md` - Index and usage guide
- `generate_latex_docs.py` - Automation script

### Next: Selective Deep-Dive
When needed, we can:
1. Download specific datasets of interest
2. Analyze actual data structure
3. Extend LaTeX docs to full YAML models (like SO-CPR)
4. Document linkages with other sources

---

**Last Updated**: 2026-03-16  
**Project Phase**: Interactive Knowledge Graph (Phase 2 Complete)  
**Next Milestone**: Dataset Registry & Additional Data Catalogs
