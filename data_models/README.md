# BlueAnt Data Sources Documentation

This directory contains LaTeX documentation for all 99 data sources available through the BlueAnt R package.

## Summary

- **Total Sources**: 99
- **Format**: LaTeX (.tex files)
- **Generated**: March 12, 2026
- **Viewing**: Open .tex files in VS Code or compile with `pdflatex <filename>.tex`

## Source Categories

### BIOLOGICAL (6 sources)
- Southern Ocean Continuous Plankton Recorder ✅ (detailed YAML + LaTeX)
- SCAR RAATD model outputs
- SCAR RAATD data filtered
- SCAR RAATD data standardised
- Myctobase
- SEAPODYM Zooplankton & Micronekton

### SEA ICE (20 sources)
Satellite-derived sea ice concentration, extent, freeboard data from various sensors (SMMR, SSM/I, SSMIS, AMSR-E, AMSR2, ICESat-2)

### SEA SURFACE TEMPERATURE (10 sources)
SST products from OSTIA, NOAA, Pathfinder, Reynolds, etc.

### OCEAN COLOR (11 sources)
Chlorophyll-a and ocean color data from MODIS, SeaWiFS, VIIRS, etc.

### TOPOGRAPHY (31 sources)
DEMs, bathymetry, coastlines (ETOPO, GEBCO, Bedmap, Antarctic Digital Database, etc.)

### OCEANOGRAPHIC (9 sources)
Argo floats, SSH, currents, ocean reanalysis

### ALTIMETRY (7 sources)
Satellite altimetry data for sea surface height

### METEOROLOGICAL (1 source)
AMPS grib files

### REANALYSIS (3 sources)
NCEP, ERA-Interim reanalysis products

### SPECIES DISTRIBUTION MODELING (1 source)
Environmental data for SDM

## File Organization

```
data_models/
├── README.md (this file)
├── SO-CPR.yaml (detailed data model for SO-CPR)
├── SO-CPR.tex (detailed LaTeX doc for SO-CPR)
├── <source_name>.tex (98 other LaTeX files)
```

## Usage

### View in VS Code
```bash
code data_models/<filename>.tex
```

### Compile to PDF
```bash
cd data_models
pdflatex <filename>.tex
```

### View all sources
```bash
ls data_models/*.tex
```

## Notes

- **Storage-Efficient**: These are metadata-only documentation files (~1-2 KB each)
- **No Data Downloaded**: Actual data files are NOT included (would be TBs)
- **Linkage-Ready**: Each document can be extended with full data model once downloaded
- **Template Available**: SO-CPR shows the full detailed structure

## Next Steps

1. **Prioritize**: Select which sources are most relevant for Southern Ocean research
2. **Download Selectively**: Use BlueAnt to download only needed datasets
3. **Extend Documentation**: Add full data structure details (like SO-CPR.yaml) for downloaded datasets
4. **Build Linkages**: Identify connection points between datasets

## Contact

For questions about specific data sources, refer to the contact information in each LaTeX file.
