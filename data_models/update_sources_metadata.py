#!/usr/bin/env python3
"""Add data_type, subgroup, and derives_from fields to blueant_all_sources.json."""

import json
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_PATH = os.path.join(SCRIPT_DIR, "blueant_all_sources.json")

with open(JSON_PATH, "r") as f:
    sources = json.load(f)

# ============================================================
# DATA TYPE classification
# ============================================================
DATA_TYPE_MAP = {
    # Biological
    "Southern Ocean Continuous Plankton Recorder": "in_situ",
    "SCAR RAATD model outputs": "model",
    "SCAR RAATD data filtered": "in_situ",
    "SCAR RAATD data standardised": "in_situ",
    "Myctobase": "in_situ",
    "SEAPODYM Zooplankton & Micronekton weekly potential and biomass distribution": "model",

    # Sea Ice
    "Sea Ice Concentrations from Nimbus-7 SMMR and DMSP SSM/I-SSMIS Passive Microwave Data, Version 2": "gridded",
    "Near-Real-Time DMSP SSMIS Daily Polar Gridded Sea Ice Concentrations, Version 2": "gridded",
    "NSIDC passive microwave supporting files": "ancillary",
    "Nimbus Ice Edge Points from Nimbus Visible Imagery": "imagery",
    "Artist AMSR-E sea ice concentration": "gridded",
    "Artist AMSR2 near-real-time sea ice concentration": "gridded",
    "Artist AMSR2 near-real-time 3.125km sea ice concentration": "gridded",
    "Artist AMSR2 supporting files": "ancillary",
    "CERSAT SSM/I sea ice concentration": "gridded",
    "CERSAT SSM/I sea ice concentration supporting files": "ancillary",
    "MODIS Composite Based Maps of East Antarctic Fast Ice Coverage": "imagery",
    "Circum-Antarctic landfast sea ice extent, 2000-2018 - version 2.2": "gridded",
    "Sea ice lead climatologies": "gridded",
    "National Ice Center Antarctic daily sea ice charts": "imagery",
    "Polarview Sentinel-1 imagery": "imagery",
    "ATLAS/ICESat-2 L3B Daily and Monthly Gridded Sea Ice Freeboard, Version 4": "gridded",
    "ATLAS/ICESat-2 L3B Daily and Monthly Gridded Sea Ice Freeboard, Version 5": "gridded",
    "NOAA/NSIDC Climate Data Record of Passive Microwave Sea Ice Concentration, Version 4": "gridded",
    "Near-Real-Time NOAA/NSIDC Climate Data Record of Passive Microwave Sea Ice Concentration, Version 2": "gridded",
    "OSI SAF Global Low Resolution Sea Ice Drift": "gridded",

    # SST
    "NOAA OI 1/4 Degree Daily SST AVHRR": "gridded",
    "NOAA OI 1/4 Degree Daily SST AVHRR v2": "gridded",
    "NOAA OI SST V2 High Resolution": "gridded",
    "NOAA OI SST V2": "gridded",
    "NOAA Extended Reconstructed SST V3b": "gridded",
    "NOAA Extended Reconstructed SST V5": "gridded",
    "Oceandata MODIS Terra Level-3 mapped monthly 9km SST": "gridded",
    "Oceandata MODIS Aqua Level-3 mapped monthly 9km SST": "gridded",
    "GHRSST Level 4 MUR Global Foundation SST v4.1": "gridded",
    "CMEMS Global Ocean OSTIA Sea Surface Temperature and Sea Ice Analysis": "gridded",

    # Ocean Color
    "Oceandata SeaWiFS Level-3 mapped monthly 9km chl-a": "gridded",
    "Oceandata MODIS Aqua Level-3 mapped daily 4km chl-a": "gridded",
    "Oceandata MODIS Aqua Level-3 mapped monthly 9km chl-a": "gridded",
    "Oceandata VIIRS Level-3 mapped daily 4km chl-a": "gridded",
    "Oceandata VIIRS Level-3 mapped monthly 9km chl-a": "gridded",
    "Oceandata VIIRS Level-3 mapped seasonal 9km chl-a": "gridded",
    "Oceandata VIIRS Level-3 binned daily RRS": "gridded",
    "Oceandata MODIS Aqua Level-3 binned daily RRS": "gridded",
    "Oceandata SeaWiFS Level-3 binned daily RRS": "gridded",
    "Oceandata VIIRS Level-3 mapped 32-day 9km chl-a": "gridded",
    "Southern Ocean summer chlorophyll-a climatology (Johnson)": "model",

    # Topography
    "Smith and Sandwell bathymetry": "gridded",
    "GEBCO 2024 bathymetry": "gridded",
    "GEBCO 2021 bathymetry": "gridded",
    "GEBCO 2021 sub-ice bathymetry": "gridded",
    "GEBCO 2021 type identifier grid": "ancillary",
    "GEBCO 2019 bathymetry": "gridded",
    "GEBCO 2014 bathymetry": "gridded",
    "GEBCO 2014 bathymetry SID": "ancillary",
    "ETOPO1 bathymetry": "gridded",
    "ETOPO2 bathymetry": "gridded",
    "Bedmap2": "gridded",
    "Kerguelen Plateau bathymetric grid 2010": "gridded",
    "Revision of the Kerguelen Plateau bathymetric grid": "gridded",
    "AusBathyTopo (Kerguelen Plateau) 100m 2022": "gridded",
    "George V bathymetry": "gridded",
    "Geoscience Australia multibeam bathymetric grids of the Macquarie Ridge": "gridded",
    "IBCSO bathymetry": "gridded",
    "IBCSO chart for printing": "ancillary",
    "IBCSOv2 bathymetry": "gridded",
    "IBCSO Annual Release": "gridded",
    "RTOPO-1 Antarctic ice shelf topography": "gridded",
    "Radarsat Antarctic digital elevation model V2": "gridded",
    "Cryosat-2 digital elevation model": "gridded",
    "Natural Earth 10m physical vector data": "vector",
    "GSHHG coastline data": "vector",
    "Antarctic Digital Database high resolution polygons v7.9": "vector",
    "Antarctic Digital Database medium resolution polygons v7.9": "vector",
    "Shuttle Radar Topography Mission elevation data SRTMGL1 V3": "gridded",
    "Reference Elevation Model of Antarctica mosaic tiles": "gridded",
    "EGM2008 Global 2.5 Minute Geoid Undulations": "gridded",
    "AAS_4116_Coastal_Complexity": "vector",

    # Oceanographic
    "CSIRO Atlas of Regional Seas 2009": "gridded",
    "World Ocean Atlas 2009": "gridded",
    "World Ocean Atlas 2013 V2": "gridded",
    "World Ocean Atlas 2018": "gridded",
    "Argo ocean basin data (USGODAE)": "in_situ",
    "Argo profile data": "in_situ",
    "Argo profile data (USGODAE)": "in_situ",
    "Roemmich-Gilson Argo Climatology": "gridded",
    "Effects of Sound on the Marine Environment": "model",

    # Altimetry
    "CMEMS global gridded SSH reprocessed (1993-ongoing)": "gridded",
    "CMEMS global gridded SSH near-real-time": "gridded",
    "Global Ocean Mean Dynamic Topography": "gridded",
    "Near-real-time finite size Lyapunov exponents": "gridded",
    "Delayed-time finite size Lyapunov exponents": "gridded",
    "WAVERYS Global Ocean Waves Reanalysis": "model",
    "Gridded Sea Level Heights and geostrophic currents - Antarctic Ocean": "gridded",

    # Meteorological
    "Antarctic Mesoscale Prediction System grib files": "model",

    # Reanalysis
    "NCEP-DOE Reanalysis 2 monthly averages": "model",
    "NCEP-DOE Reanalysis 1 monthly averages": "model",
    "CCMP Wind Product V2": "gridded",

    # SDM
    "Southern Ocean marine environmental data": "gridded",
}

# ============================================================
# SUBGROUP classification
# ============================================================
SUBGROUP_MAP = {
    # Biological
    "Southern Ocean Continuous Plankton Recorder": "Plankton Surveys",
    "Myctobase": "Plankton Surveys",
    "SCAR RAATD model outputs": "Animal Tracking",
    "SCAR RAATD data filtered": "Animal Tracking",
    "SCAR RAATD data standardised": "Animal Tracking",
    "SEAPODYM Zooplankton & Micronekton weekly potential and biomass distribution": "Ecosystem Models",

    # Sea Ice
    "Sea Ice Concentrations from Nimbus-7 SMMR and DMSP SSM/I-SSMIS Passive Microwave Data, Version 2": "Sea Ice Concentration",
    "Near-Real-Time DMSP SSMIS Daily Polar Gridded Sea Ice Concentrations, Version 2": "Sea Ice Concentration",
    "Artist AMSR-E sea ice concentration": "Sea Ice Concentration",
    "Artist AMSR2 near-real-time sea ice concentration": "Sea Ice Concentration",
    "Artist AMSR2 near-real-time 3.125km sea ice concentration": "Sea Ice Concentration",
    "CERSAT SSM/I sea ice concentration": "Sea Ice Concentration",
    "NOAA/NSIDC Climate Data Record of Passive Microwave Sea Ice Concentration, Version 4": "Sea Ice Concentration",
    "Near-Real-Time NOAA/NSIDC Climate Data Record of Passive Microwave Sea Ice Concentration, Version 2": "Sea Ice Concentration",
    "MODIS Composite Based Maps of East Antarctic Fast Ice Coverage": "Landfast Ice & Ice Edge",
    "Circum-Antarctic landfast sea ice extent, 2000-2018 - version 2.2": "Landfast Ice & Ice Edge",
    "Nimbus Ice Edge Points from Nimbus Visible Imagery": "Landfast Ice & Ice Edge",
    "National Ice Center Antarctic daily sea ice charts": "Landfast Ice & Ice Edge",
    "Sea ice lead climatologies": "Landfast Ice & Ice Edge",
    "ATLAS/ICESat-2 L3B Daily and Monthly Gridded Sea Ice Freeboard, Version 4": "Sea Ice Freeboard",
    "ATLAS/ICESat-2 L3B Daily and Monthly Gridded Sea Ice Freeboard, Version 5": "Sea Ice Freeboard",
    "OSI SAF Global Low Resolution Sea Ice Drift": "Sea Ice Dynamics",
    "Polarview Sentinel-1 imagery": "Imagery & Ancillary",
    "NSIDC passive microwave supporting files": "Imagery & Ancillary",
    "CERSAT SSM/I sea ice concentration supporting files": "Imagery & Ancillary",
    "Artist AMSR2 supporting files": "Imagery & Ancillary",

    # SST
    "NOAA OI 1/4 Degree Daily SST AVHRR": "Optimum Interpolation SST",
    "NOAA OI 1/4 Degree Daily SST AVHRR v2": "Optimum Interpolation SST",
    "NOAA OI SST V2 High Resolution": "Optimum Interpolation SST",
    "NOAA OI SST V2": "Optimum Interpolation SST",
    "NOAA Extended Reconstructed SST V3b": "Reconstructed SST",
    "NOAA Extended Reconstructed SST V5": "Reconstructed SST",
    "Oceandata MODIS Terra Level-3 mapped monthly 9km SST": "Single-Sensor Satellite SST",
    "Oceandata MODIS Aqua Level-3 mapped monthly 9km SST": "Single-Sensor Satellite SST",
    "GHRSST Level 4 MUR Global Foundation SST v4.1": "Multi-Sensor Blended SST",
    "CMEMS Global Ocean OSTIA Sea Surface Temperature and Sea Ice Analysis": "Multi-Sensor Blended SST",

    # Ocean Color
    "Oceandata SeaWiFS Level-3 mapped monthly 9km chl-a": "Chlorophyll-a Products",
    "Oceandata MODIS Aqua Level-3 mapped daily 4km chl-a": "Chlorophyll-a Products",
    "Oceandata MODIS Aqua Level-3 mapped monthly 9km chl-a": "Chlorophyll-a Products",
    "Oceandata VIIRS Level-3 mapped daily 4km chl-a": "Chlorophyll-a Products",
    "Oceandata VIIRS Level-3 mapped monthly 9km chl-a": "Chlorophyll-a Products",
    "Oceandata VIIRS Level-3 mapped seasonal 9km chl-a": "Chlorophyll-a Products",
    "Oceandata VIIRS Level-3 mapped 32-day 9km chl-a": "Chlorophyll-a Products",
    "Oceandata VIIRS Level-3 binned daily RRS": "Remote Sensing Reflectance",
    "Oceandata MODIS Aqua Level-3 binned daily RRS": "Remote Sensing Reflectance",
    "Oceandata SeaWiFS Level-3 binned daily RRS": "Remote Sensing Reflectance",
    "Southern Ocean summer chlorophyll-a climatology (Johnson)": "Derived Climatologies",

    # Oceanographic
    "CSIRO Atlas of Regional Seas 2009": "Ocean Climatologies",
    "World Ocean Atlas 2009": "Ocean Climatologies",
    "World Ocean Atlas 2013 V2": "Ocean Climatologies",
    "World Ocean Atlas 2018": "Ocean Climatologies",
    "Argo ocean basin data (USGODAE)": "Argo Float Data",
    "Argo profile data": "Argo Float Data",
    "Argo profile data (USGODAE)": "Argo Float Data",
    "Roemmich-Gilson Argo Climatology": "Argo Float Data",
    "Effects of Sound on the Marine Environment": "Acoustic Environment",

    # Altimetry
    "CMEMS global gridded SSH reprocessed (1993-ongoing)": "Sea Surface Height",
    "CMEMS global gridded SSH near-real-time": "Sea Surface Height",
    "Global Ocean Mean Dynamic Topography": "Sea Surface Height",
    "Gridded Sea Level Heights and geostrophic currents - Antarctic Ocean": "Sea Surface Height",
    "Near-real-time finite size Lyapunov exponents": "Lagrangian Dynamics",
    "Delayed-time finite size Lyapunov exponents": "Lagrangian Dynamics",
    "WAVERYS Global Ocean Waves Reanalysis": "Wave Reanalysis",

    # Reanalysis
    "NCEP-DOE Reanalysis 2 monthly averages": "Atmospheric Reanalysis",
    "NCEP-DOE Reanalysis 1 monthly averages": "Atmospheric Reanalysis",
    "CCMP Wind Product V2": "Wind Products",
}

# ============================================================
# DERIVES_FROM links (name of parent source)
# ============================================================
DERIVES_FROM_MAP = {
    # Biological: standardised → filtered → model outputs
    "SCAR RAATD data filtered": "SCAR RAATD data standardised",
    "SCAR RAATD model outputs": "SCAR RAATD data filtered",

    # Sea Ice
    "Near-Real-Time DMSP SSMIS Daily Polar Gridded Sea Ice Concentrations, Version 2":
        "Sea Ice Concentrations from Nimbus-7 SMMR and DMSP SSM/I-SSMIS Passive Microwave Data, Version 2",
    "NSIDC passive microwave supporting files":
        "Sea Ice Concentrations from Nimbus-7 SMMR and DMSP SSM/I-SSMIS Passive Microwave Data, Version 2",
    "Near-Real-Time NOAA/NSIDC Climate Data Record of Passive Microwave Sea Ice Concentration, Version 2":
        "NOAA/NSIDC Climate Data Record of Passive Microwave Sea Ice Concentration, Version 4",
    "ATLAS/ICESat-2 L3B Daily and Monthly Gridded Sea Ice Freeboard, Version 5":
        "ATLAS/ICESat-2 L3B Daily and Monthly Gridded Sea Ice Freeboard, Version 4",
    "Circum-Antarctic landfast sea ice extent, 2000-2018 - version 2.2":
        "MODIS Composite Based Maps of East Antarctic Fast Ice Coverage",
    "Artist AMSR2 near-real-time 3.125km sea ice concentration":
        "Artist AMSR2 near-real-time sea ice concentration",
    "Artist AMSR2 supporting files":
        "Artist AMSR2 near-real-time sea ice concentration",
    "CERSAT SSM/I sea ice concentration supporting files":
        "CERSAT SSM/I sea ice concentration",

    # SST
    "NOAA OI 1/4 Degree Daily SST AVHRR": "NOAA OI 1/4 Degree Daily SST AVHRR v2",
    "NOAA OI SST V2 High Resolution": "NOAA OI 1/4 Degree Daily SST AVHRR",
    "NOAA Extended Reconstructed SST V5": "NOAA Extended Reconstructed SST V3b",

    # Ocean Color
    "Oceandata MODIS Aqua Level-3 mapped daily 4km chl-a": "Oceandata MODIS Aqua Level-3 binned daily RRS",
    "Oceandata MODIS Aqua Level-3 mapped monthly 9km chl-a": "Oceandata MODIS Aqua Level-3 mapped daily 4km chl-a",
    "Oceandata VIIRS Level-3 mapped daily 4km chl-a": "Oceandata VIIRS Level-3 binned daily RRS",
    "Oceandata VIIRS Level-3 mapped monthly 9km chl-a": "Oceandata VIIRS Level-3 mapped daily 4km chl-a",
    "Oceandata VIIRS Level-3 mapped seasonal 9km chl-a": "Oceandata VIIRS Level-3 mapped monthly 9km chl-a",
    "Oceandata VIIRS Level-3 mapped 32-day 9km chl-a": "Oceandata VIIRS Level-3 mapped daily 4km chl-a",
    "Oceandata SeaWiFS Level-3 mapped monthly 9km chl-a": "Oceandata SeaWiFS Level-3 binned daily RRS",
    "Southern Ocean summer chlorophyll-a climatology (Johnson)": "Oceandata MODIS Aqua Level-3 binned daily RRS",

    # Oceanographic
    "World Ocean Atlas 2013 V2": "World Ocean Atlas 2009",
    "World Ocean Atlas 2018": "World Ocean Atlas 2013 V2",
    "Roemmich-Gilson Argo Climatology": "Argo profile data",
    "Argo profile data (USGODAE)": "Argo profile data",
    "Argo ocean basin data (USGODAE)": "Argo profile data",

    # Altimetry
    "CMEMS global gridded SSH near-real-time": "CMEMS global gridded SSH reprocessed (1993-ongoing)",
    "Delayed-time finite size Lyapunov exponents": "Near-real-time finite size Lyapunov exponents",

    # Reanalysis
    "NCEP-DOE Reanalysis 2 monthly averages": "NCEP-DOE Reanalysis 1 monthly averages",
}

# ============================================================
# Apply all fields
# ============================================================
unmatched = []
for src in sources:
    name = src["name"]

    # data_type
    if name in DATA_TYPE_MAP:
        src["data_type"] = DATA_TYPE_MAP[name]
    else:
        src["data_type"] = "gridded"  # default
        unmatched.append(name)

    # subgroup (don't overwrite existing topography subgroups)
    if name in SUBGROUP_MAP:
        src["subgroup"] = SUBGROUP_MAP[name]

    # derives_from
    if name in DERIVES_FROM_MAP:
        src["derives_from"] = DERIVES_FROM_MAP[name]

if unmatched:
    print(f"WARNING: {len(unmatched)} sources not in DATA_TYPE_MAP (defaulted to 'gridded'):")
    for n in unmatched:
        print(f"  - {n}")

with open(JSON_PATH, "w") as f:
    json.dump(sources, f, indent=2, ensure_ascii=False)

# Summary
from collections import Counter
type_counts = Counter(s["data_type"] for s in sources)
subgroup_counts = Counter(s.get("subgroup", "NONE") for s in sources)
derives_count = sum(1 for s in sources if "derives_from" in s)

print(f"\nTotal sources: {len(sources)}")
print(f"\nData types: {dict(type_counts)}")
print(f"\nSubgroups: {dict(subgroup_counts)}")
print(f"\nDerives_from links: {derives_count}")
