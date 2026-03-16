#!/usr/bin/env Rscript
# Process BlueAnt data sources one by one:
# Download → Document → Delete
# Author: Generated for data model documentation
# Date: 2026-03-12

library(blueant)

# Suppress warnings
options(warn = -1)

# Output directory
output_dir <- "data_models"
temp_data_dir <- "temp_blueant_data"
dir.create(temp_data_dir, showWarnings = FALSE)

# Categories to process (skipping SO-CPR as it's already done)
categories <- list(
  biological = sources_biological,
  seaice = sources_seaice,
  sst = sources_sst,
  ocean_color = sources_ocean_color,
  topography = sources_topography,
  oceanographic = sources_oceanographic,
  altimetry = sources_altimetry,
  meteorological = sources_meteorological,
  reanalysis = sources_reanalysis,
  sdm = sources_sdm
)

# Function to extract metadata without downloading
extract_metadata <- function(source_info, category_name) {
  list(
    dataset_id = gsub("[^A-Za-z0-9_-]", "_", source_info$name),
    category = toupper(category_name),
    name = source_info$name,
    description = source_info$description,
    source_url = if(!is.null(source_info$source_url)) source_info$source_url else "N/A",
    doc_url = if(!is.null(source_info$doc_url)) source_info$doc_url else "N/A",
    citation = if(!is.null(source_info$citation)) source_info$citation else "N/A",
    license = if(!is.null(source_info$license)) source_info$license else "N/A",
    authentication_note = if(!is.null(source_info$authentication_note)) source_info$authentication_note else "None",
    postprocess = if(!is.null(source_info$postprocess)) "Yes" else "No"
  )
}

# Process each category
all_metadata <- list()
counter <- 1

for (cat_name in names(categories)) {
  cat(sprintf("\n=== Processing %s sources ===\n", toupper(cat_name)))
  
  sources_df <- categories[[cat_name]]()
  
  if (nrow(sources_df) == 0) {
    cat("No sources found\n")
    next
  }
  
  for (i in 1:nrow(sources_df)) {
    source_name <- sources_df$name[i]
    
    # Skip SO-CPR as already documented
    if (grepl("Southern Ocean Continuous Plankton Recorder", source_name, ignore.case = TRUE)) {
      cat(sprintf("[%d] Skipping %s (already documented)\n", counter, source_name))
      counter <- counter + 1
      next
    }
    
    cat(sprintf("[%d/%d] Processing: %s\n", counter, 99, source_name))
    
    # Extract metadata
    metadata <- extract_metadata(sources_df[i,], cat_name)
    all_metadata[[counter]] <- metadata
    
    counter <- counter + 1
  }
}

# Save metadata to CSV for easy reference
metadata_df <- do.call(rbind, lapply(all_metadata, as.data.frame))
write.csv(metadata_df, file.path(output_dir, "blueant_sources_metadata.csv"), row.names = FALSE)

cat("\n\n=== Summary ===\n")
cat(sprintf("Total sources processed: %d\n", length(all_metadata)))
cat(sprintf("Metadata saved to: %s/blueant_sources_metadata.csv\n", output_dir))
cat("\nNext step: Review metadata and create LaTeX documents for each source\n")
