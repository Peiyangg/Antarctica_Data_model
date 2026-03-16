# Knowledge Graph: Southern Ocean Biodiversity Data Integration

## Visual Network Structure

```
                    🌡️ Meteorological (1)
                          │
                          │ forcing
                          ↓
    ❄️ Sea Ice (20) ← ← ← SST (10) → → → 🔵 Altimetry (7)
           ↓                ↓                      ↓
           │ habitat        │ temperature          │ currents
           │                │                      │
           ↓                ↓                      ↓
      🔴 BIOLOGICAL ← ← ← 🌊 Oceanographic (9)
         DATA (6)        
           ↑                ↑
           │ food           │ spatial steering
           │                │
           ↓                ↓
    🌿 Ocean Color (11)   🗻 Bathymetry (31)


    Supporting Framework:
    📊 Reanalysis (3) ────→ Gap-filling
    🎯 SDM Layers (1) ────→ Modeling
```

---

## Node Categories

### 🔴 **Response Variable** (What we're studying)
**Biological Data (6 sources)**
- **Examples**: SO-CPR zooplankton, RAATD animal tracking, Myctobase
- **Role**: Biodiversity patterns and distributions
- **Key Dataset**: Southern Ocean Continuous Plankton Recorder Database

---

### 🔵 **Primary Drivers** (Direct environmental controls)

**❄️ Sea Ice Observations (20 sources)**
- **Examples**: NSIDC sea ice concentration, Ice extent/phenology
- **Link to Biology**: Habitat control for ice-dependent species (krill, penguins, seals)
- **Method**: Spatial-temporal matching
- **Analysis**: Correlate SO-CPR krill abundance with sea ice retreat timing

**🌡️ Sea Surface Temperature (10 sources)**
- **Examples**: NOAA SST, OSTIA, Reynolds OI SST
- **Link to Biology**: Thermal tolerance controls species distribution
- **Method**: Extract SST at biological observation points
- **Analysis**: Model zooplankton species distributions along SST gradients

**🌿 Ocean Color / Chlorophyll-a (11 sources)**
- **Examples**: MODIS chl-a, VIIRS, SeaWiFS
- **Link to Biology**: Food web (phytoplankton → zooplankton)
- **Method**: Time-lag correlation (2-4 week lag)
- **Analysis**: Compare SO-CPR phytoplankton color index with satellite chl-a

**🌊 Oceanographic Data (9 sources)**
- **Examples**: Argo floats, SSH, Currents
- **Link to Biology**: Physical transport and connectivity
- **Method**: Trajectory modeling, frontal detection
- **Analysis**: Track zooplankton dispersal along ACC currents

---

### 🟡 **Secondary Drivers** (Indirect controls)

**🔵 Altimetry (7 sources)**
- **Role**: Ocean circulation and eddy detection
- **Links**: Maps currents (→ Oceanographic), detects fronts (→ SST)

**🌡️ Meteorological Data (1 source)**
- **Role**: Atmospheric forcing on ocean and ice
- **Links**: Drives ice dynamics (→ Sea Ice), causes upwelling (→ Ocean Color)

---

### 🟢 **Contextual** (Framework and reference)

**🗻 Bathymetry/Topography (31 sources)**
- **Examples**: GEBCO, Bedmap2, ETOPO
- **Link to Biology**: Habitat structure (shelf vs slope vs deep)
- **Method**: Spatial classification by depth zones
- **Role**: Static spatial framework for ALL analysis

**📊 Reanalysis Products (3 sources)**
- **Examples**: NCEP, ERA-Interim
- **Link to Biology**: Gap-filling and long-term baseline
- **Role**: Temporal context and validation

**🎯 SDM Environmental Layers (1 source)**
- **Link to Biology**: Integrated predictors for species distribution models
- **Role**: Modeling framework

---

## Primary Linkages to Biological Data

```
DIRECT CONNECTIONS (Bold Arrows):

1. Sea Ice → Biological
   └─ Habitat control (ice-dependent species)
   
2. SST → Biological
   └─ Thermal tolerance (species distribution)
   
3. Ocean Color → Biological
   └─ Food web (phytoplankton → zooplankton)
   
4. Oceanographic → Biological
   └─ Transport & connectivity (currents)
   
5. Bathymetry → Biological
   └─ Habitat structure (depth/topography)
   
6. Reanalysis → Biological
   └─ Gap-filling & validation
   
7. SDM → Biological
   └─ Integrated environmental predictors
```

---

## Secondary Linkages (Physical Coupling)

```
Physical-Physical Connections:

SST ↔ Sea Ice
└─ Energy balance (ice formation/melt)

SST ↔ Ocean Color
└─ Physical-biological coupling (fronts, blooms)

Meteorological → Sea Ice
└─ Atmospheric forcing (wind, temperature)

Meteorological → Ocean Color
└─ Wind-driven mixing (nutrient upwelling)

Altimetry → Oceanographic
└─ Current mapping (SSH → geostrophy)

Altimetry → SST
└─ Front detection (eddies, boundaries)

Bathymetry → Sea Ice
└─ Polynya locations (bathymetric control)

Bathymetry → Oceanographic
└─ Topographic steering of currents
```

---

## Example Analysis Workflows

### 🦐 **Krill Habitat Modeling**
```
OBJECTIVE: Predict Antarctic krill distribution

DATA INTEGRATION:
├─ PRIMARY: Biological (SO-CPR krill observations)
├─ SUPPORTING:
│  ├─ Sea Ice (habitat - critical for krill)
│  ├─ SST (temperature preference 0-2°C)
│  └─ Ocean Color (food availability - chl-a)
└─ CONTEXTUAL:
   ├─ Bathymetry (shelf areas preferred)
   └─ Oceanographic (frontal zones as boundaries)

METHOD: Species Distribution Modeling (GLM, MaxEnt, Random Forest)
OUTPUT: Habitat suitability maps, future climate projections
```

---

### 🌍 **Climate Change Impact Assessment**
```
OBJECTIVE: Assess biological responses to warming

DATA INTEGRATION:
├─ PRIMARY: Biological (long-term community trends)
├─ SUPPORTING:
│  ├─ SST (warming signal)
│  ├─ Sea Ice (decline)
│  └─ Ocean Color (productivity changes)
└─ CONTEXTUAL:
   ├─ Reanalysis (long-term baseline)
   └─ Bathymetry (regional context)

METHOD: Time series analysis, regime shift detection
OUTPUT: Attribution of biological changes to climate drivers
```

---

### 🗺️ **Bioregionalization**
```
OBJECTIVE: Define ecological regions

DATA INTEGRATION:
├─ PRIMARY: Biological (community composition)
├─ SUPPORTING:
│  ├─ SST (thermal zones)
│  ├─ Sea Ice (ice zones)
│  └─ Oceanographic (frontal positions)
└─ CONTEXTUAL:
   └─ Bathymetry (depth zones)

METHOD: Cluster analysis, classification
OUTPUT: Biogeographic regions, biodiversity hotspots
```

---

## Integration Challenges & Solutions

| Challenge | Issue | Solution |
|-----------|-------|----------|
| **Resolution Mismatch** | CPR ~5nm vs satellite 4-25km | Aggregate to coarsest resolution, multi-scale modeling |
| **Temporal Gaps** | Irregular CPR vs daily satellite | Use reanalysis for gap-filling, focus on overlap periods |
| **Cloud Masking** | Ocean color gaps in Southern Ocean | Composite multiple sensors, use climatologies |
| **Validation** | Limited in-situ data | Cross-validate satellite products where possible |

---

## Recommended Tools

### **Spatial Matching**
- `xarray` - Multi-dimensional arrays
- `pyresample` - Resampling/regridding
- `rasterio` - Raster data handling

### **Temporal Alignment**
- `pandas` - Time series
- `xarray` - Temporal indexing

### **Visualization**
- `matplotlib` - Plotting
- `cartopy` - Maps
- `seaborn` - Statistical plots

### **Analysis**
- `scipy` - Statistical analysis
- `scikit-learn` - Machine learning
- `statsmodels` - Time series

### **Graph Visualization**
- `networkx` - Graph analysis (this knowledge graph!)
- `plotly` - Interactive graphs
- `cytoscape` - Network visualization

---

## Summary Statistics

**Total Nodes**: 10 data categories  
**Total Edges**: 15 linkages  

**Connections to Biological Data**: 7 direct linkages
1. Sea Ice → habitat control
2. SST → thermal tolerance
3. Ocean Color → food web
4. Oceanographic → transport
5. Bathymetry → spatial structure
6. Reanalysis → temporal context
7. SDM → modeling framework

**Secondary Physical Linkages**: 8 connections supporting multi-source integration

---

## Key Insight

The **Biological Data** (especially SO-CPR) sits at the **center** of the knowledge graph, with:
- **4 Primary environmental drivers** providing direct controls
- **Static bathymetry** providing spatial context for ALL variables
- **Secondary drivers** linking environmental variables together
- **Reanalysis & SDM** providing temporal/modeling framework

This structure enables **holistic ecosystem analysis** by combining:
- Direct observations (CPR)
- Satellite remote sensing (SST, Ice, Ocean Color)  
- In-situ measurements (Argo, oceanographic)
- Static reference (bathymetry)
- Model products (reanalysis, SDM)

**Result**: Comprehensive understanding of Southern Ocean biodiversity patterns and their environmental drivers! 🐧🌊
