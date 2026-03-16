# Glossary: Key Terms in Southern Ocean Data Integration

## Acronyms and Technical Terms

### **Species Distribution Models (SDM)**

**Full Name:** Species Distribution Models (or Modeling)

**What it is:**
- Statistical/machine learning models that predict species distributions
- Also called "Ecological Niche Modeling" or "Habitat Suitability Modeling"
- **Type of product**: Model-based predictions filling spatial gaps in species observations

**Purpose:**
- Predict where species are likely to occur based on environmental conditions
- Understand what environmental factors control species distributions

**How it works:**
```
Known species locations + Environmental data → Statistical model → Predicted distribution map

Example:
Antarctic krill observations + (SST, sea ice, chlorophyll, depth) → Model → Krill habitat map
```

**In BlueAnt context:**
- The "SDM Environmental Layers" category contains pre-processed environmental data
- These are ready-to-use predictors for species distribution models
- Saves time vs. downloading and processing all environmental data separately

**Common SDM methods:**
- MaxEnt (Maximum Entropy)
- GLM (Generalized Linear Models)
- Random Forest
- Boosted Regression Trees (BRT)

**Example use:**
- You have SO-CPR observations of where krill were found
- SDM layers provide temperature, ice, chlorophyll data at those locations
- Model learns: "Krill prefer 0-2°C water, near ice edge, with moderate chlorophyll"
- Predict: "Krill likely occur in these other areas with similar conditions"

---

### **Sea Surface Temperature (SST)**

**Full Name:** Sea Surface Temperature

**What it is:**
- Temperature of the ocean's surface (top few millimeters to meters)
- Measured in °C or °K
- **Type of product**: Direct observations (satellite or in-situ measurements)

**Why it matters:**
- **For marine life:**
  - Controls where species can survive (thermal tolerance)
  - Affects metabolism, growth, reproduction
  - Creates thermal barriers (cold vs warm water species can't mix)
  
- **For ocean physics:**
  - Drives ocean circulation
  - Influences sea ice formation/melting
  - Affects atmosphere-ocean heat exchange

**How it's measured:**

1. **Satellite remote sensing** (most common):
   - Infrared sensors measure heat radiation from ocean surface
   - Daily global coverage
   - Resolution: 1-25 km
   - **Limitation**: Can't see through clouds!
   - **Examples in BlueAnt**: NOAA AVHRR, OSTIA, Reynolds OI SST

2. **In-situ (direct measurement)**:
   - Ships, buoys, Argo floats
   - More accurate but sparse coverage
   - **Examples**: SO-CPR measures water temperature directly

**SST in Southern Ocean:**
- Range: -1.94°C (near freezing) to 19.59°C (subtropical waters)
- Key features:
  - **Antarctic Circumpolar Current (ACC)**: Strong SST gradients mark frontal zones
  - **Polar Front**: Sharp temperature change (5-8°C to 2-4°C)
  - **Ice edge**: SST near freezing point where sea ice forms

**Why it links to biological data:**
- Different plankton species have temperature preferences
- SST gradients (fronts) concentrate food and predators
- Warming SST → species range shifts, changes in community composition

---

### **Reanalysis Products**

**Full Name:** Atmospheric/Ocean Reanalysis (not an acronym)

**What it is:**
- **Re-analysis** = "Re-analyzing" past weather/ocean observations using modern computer models
- **Type of product**: Model-based reconstruction filling temporal and spatial gaps in environmental observations
- Combines sparse historical observations with physics-based models
- Creates consistent, complete datasets for past decades (back to 1940s)

**The gap-filling problem both Reanalysis and Species Distribution Models solve:**

**Environmental Observations (Reanalysis addresses this):**
```
PROBLEM:
Observations are sparse in space and time:
├─ Satellite data (gaps due to clouds, sensor failures)
├─ Ship measurements (only along ship tracks, irregular)
├─ Weather stations (only on land/islands)
└─ Buoys/floats (limited coverage, especially in Southern Ocean)

Result: Patchy data with many gaps in space and time
```

**Species Observations (Species Distribution Models address this):**
```
PROBLEM:
Species are only observed at limited locations:
├─ SO-CPR samples along ship routes (not everywhere)
├─ Surveys are seasonal (summer-biased)
├─ Vast ocean areas never sampled
└─ Want to know: Where else might the species occur?

Result: We only know species presence at a few points, not the full distribution
```

**SOLUTION - Both use models to fill gaps:**

**Reanalysis approach:**
```
Sparse environmental observations + Physics laws + Computer model
→ Complete gridded dataset for every location and time
→ Example: 6-hour data at 0.25° resolution globally since 1940
```

**Species Distribution Model approach:**
```
Sparse species observations + Environmental data + Statistical model
→ Predicted species distribution map for entire region
→ Example: Krill habitat suitability for whole Southern Ocean
```

**How Reanalysis works (filling environmental gaps):**
1. Gather all available observations from the past (satellites, ships, stations, buoys)
2. Run a modern weather/ocean model (same physics used for weather forecasts)
3. "Assimilate" (blend) observations into the model at locations/times where data exists
4. Model fills gaps using physical laws:
   - Example: "If temperature is X here and wind is Y, physics says temperature must be Z over there"
   - Uses equations for heat transfer, fluid dynamics, etc.
5. Output: Complete gridded dataset for entire globe, every time step (e.g., every 6 hours)
6. **Key point**: Model output constrained by real observations where they exist

**How Species Distribution Models work (filling species distribution gaps):**
1. Gather species observations (e.g., SO-CPR krill presence/absence)
2. Extract environmental conditions at those locations (SST, ice, chlorophyll, depth)
3. Statistical model learns relationship:
   - Example: "Krill found where SST = 0-2°C AND ice nearby AND chlorophyll moderate"
4. Apply learned relationship to predict species occurrence everywhere:
   - "These other areas have similar conditions → krill likely there too"
5. Output: Habitat suitability map or predicted species distribution
6. **Key point**: Statistical correlation, not physical laws

**Examples in BlueAnt:**
- **NCEP Reanalysis**: Atmospheric data (wind, temperature, pressure) from 1948-present
- **ERA-Interim**: High-quality global atmospheric reanalysis (1979-2019)
- **Ocean reanalysis**: Similar but for ocean variables (temperature, currents, salinity)

**Why it's useful for Southern Ocean research:**

1. **Gap-filling:**
   - Southern Ocean has few observations (harsh conditions, remote)
   - Reanalysis fills gaps between sparse ship/buoy measurements
   
2. **Long-term context:**
   - Satellites only go back to ~1980s
   - Reanalysis extends back to 1940s-1970s
   - Provides climate baseline

3. **Missing variables:**
   - Biological surveys don't measure wind, precipitation, etc.
   - Reanalysis provides these additional environmental drivers

4. **Consistency:**
   - Multiple satellite sensors over time (different calibrations)
   - Reanalysis blends them into consistent time series

**Use with biological data:**
- Link SO-CPR observations to reanalysis wind data (upwelling events)
- Extend short biological time series using long-term environmental baseline
- Validate satellite products in data-sparse regions

**Key Difference: Reanalysis vs Species Distribution Models**

| Aspect | Reanalysis | Species Distribution Models |
|--------|------------|----------------------------|
| **What gaps filled** | Environmental data (temperature, wind, etc.) | Species distributions |
| **Model type** | Physics-based (weather/ocean model) | Statistical/machine learning |
| **Basis** | Physical laws (fluid dynamics, thermodynamics) | Correlation (species-environment relationship) |
| **Constraints** | Real observations + physics | Species observations + environmental data |
| **Temporal** | Hindcast (reconstruct past) | Current or future projections |
| **Output** | Complete environmental fields | Predicted species presence/habitat suitability |
| **Accuracy** | Better where observations dense | Better where species well-sampled |

**Limitations of Reanalysis:**
- Not "real data" - it's model output constrained by observations
- Less accurate in poorly observed regions (like Southern Ocean!)
- Model errors can propagate where no observations exist
- Should validate against independent in-situ data where possible

**Limitations of Species Distribution Models:**
- Only as good as species observations (garbage in, garbage out)
- Assumes species-environment relationships are stable (may not hold under climate change)
- Correlation ≠ causation (may miss important factors)
- Can't predict well outside observed environmental range

---

## Quick Reference Table

| Term | Stands For | What It Is | Why It Matters for Biodiversity |
|------|-----------|------------|--------------------------------|
| **SDM** | Species Distribution Models | Statistical models predicting where species occur (fills spatial gaps) | Links sparse species observations to environmental predictors |
| **SST** | Sea Surface Temperature | Ocean surface temperature (direct observation) | Controls species thermal tolerance & distribution |
| **Reanalysis** | Atmospheric/Ocean Reanalysis | Model-based reconstruction filling environmental data gaps | Provides complete environmental baseline for analysis |
| **CPR** | Continuous Plankton Recorder | Towed device sampling plankton (direct observation) | Primary biological data source (SO-CPR) |
| **ACC** | Antarctic Circumpolar Current | Ocean current around Antarctica | Creates fronts, transports plankton |
| **SSH** | Sea Surface Height | Ocean surface elevation | Indicates currents, eddies, fronts |
| **Chl-a** | Chlorophyll-a | Green pigment in phytoplankton | Proxy for phytoplankton abundance (food for zooplankton) |
| **NSIDC** | National Snow & Ice Data Center | US data center for ice data | Major source of sea ice products |
| **AADC** | Australian Antarctic Data Centre | Australian data center | Hosts SO-CPR database |
| **MODIS** | Moderate Resolution Imaging Spectroradiometer | NASA satellite sensor | Measures ocean color (chlorophyll) |

---

## Context in Knowledge Graph

### **SDM in the graph:**
- **Category**: Modeling framework (contextual)
- **Connection to Biological Data**: Provides pre-processed environmental predictors
- **Use case**: Instead of downloading SST, ice, chlorophyll separately, SDM layers have them ready for modeling

### **SST in the graph:**
- **Category**: Primary driver (direct environmental control)
- **Connection to Biological Data**: Temperature tolerance controls species distributions
- **Secondary connections**: 
  - Links to Sea Ice (cold SST → ice formation)
  - Links to Ocean Color (SST fronts → phytoplankton accumulation)

### **Reanalysis in the graph:**
- **Category**: Temporal context
- **Connection to Biological Data**: Gap-filling and long-term baseline
- **Use**: Extend sparse biological observations, provide additional variables not measured in surveys

---

## Practical Examples

### **Example 1: Using SST with SO-CPR**
```
Question: Do different copepod species prefer different temperatures?

Data needed:
- SO-CPR copepod observations (where species were found)
- SST at those locations

Analysis:
1. Extract SST values at each CPR segment location
2. Compare SST for segments where Species A was found vs Species B
3. Result: Species A prefers 2-4°C, Species B prefers 6-8°C
4. Conclusion: Temperature controls species distribution
```

### **Example 2: Using Reanalysis for Gap-Filling**
```
Question: How does wind affect krill abundance?

Problem:
- SO-CPR only sampled in summer
- Need wind data year-round to understand seasonal patterns

Solution:
1. Use reanalysis wind data for entire year
2. Calculate wind-driven upwelling index
3. Correlate with krill abundance from CPR
4. Result: Strong upwelling in spring → high krill in summer
```

### **Example 3: Building an SDM**
```
Question: Where will krill be under future warming?

Workflow:
1. Observations: SO-CPR krill presence/absence
2. Predictors from SDM layers: SST, sea ice, chlorophyll, depth
3. Train model: Learn krill environmental preferences
4. Current prediction: Model matches observations well
5. Future projection: Apply model to warmed SST, reduced ice
6. Result: Krill habitat shifts southward by 2050
```

---

## Related Terms You Might Encounter

**Altimetry**: Satellite measurement of sea surface height (SSH)

**In-situ**: Direct measurement (in the water), as opposed to remote sensing

**Remote sensing**: Satellite or aircraft-based observation from a distance

**Gridded data**: Data organized on a regular lat/lon grid (vs. point observations)

**Climatology**: Long-term average (e.g., "January climatology" = average of all Januaries)

**Anomaly**: Difference from long-term average (e.g., "SST is 2°C warmer than normal")

**Front**: Sharp boundary between water masses (strong temperature/salinity gradient)

**Polynya**: Area of open water surrounded by sea ice

**ACC**: Antarctic Circumpolar Current - the world's largest ocean current flowing around Antarctica

---

**Last Updated**: 2026-03-16  
**Part of**: Southern Ocean Biodiversity Data Integration Project
