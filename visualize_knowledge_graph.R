#!/usr/bin/env Rscript
# Visualize Knowledge Graph for Southern Ocean Biodiversity Data Integration

# Install packages if needed
if (!require("igraph")) install.packages("igraph", repos="http://cran.rstudio.com/")
if (!require("ggplot2")) install.packages("ggplot2", repos="http://cran.rstudio.com/")
if (!require("ggraph")) install.packages("ggraph", repos="http://cran.rstudio.com/")

library(igraph)
library(ggplot2)
library(ggraph)

# Define nodes
nodes <- data.frame(
  id = c("Biological", "SeaIce", "SST", "OceanColor", "Oceanographic",
         "Altimetry", "Meteorological", "Bathymetry", "Reanalysis", "SDM"),
  label = c("Biological Data\n(6 sources)", 
            "Sea Ice\n(20 sources)",
            "SST\n(10 sources)",
            "Ocean Color\n(11 sources)",
            "Oceanographic\n(9 sources)",
            "Altimetry\n(7 sources)",
            "Meteorological\n(1 source)",
            "Bathymetry\n(31 sources)",
            "Reanalysis\n(3 sources)",
            "SDM Layers\n(1 source)"),
  category = c("response", "primary", "primary", "primary", "primary",
               "secondary", "secondary", "context", "context", "context"),
  sources = c(6, 20, 10, 11, 9, 7, 1, 31, 3, 1),
  stringsAsFactors = FALSE
)

# Define edges (relationships)
edges <- data.frame(
  from = c("SeaIce", "SST", "OceanColor", "Oceanographic", "Bathymetry", "Reanalysis", "SDM",
           "SST", "SST", "Meteorological", "Meteorological", "Altimetry", "Altimetry",
           "Bathymetry", "Bathymetry"),
  to = c("Biological", "Biological", "Biological", "Biological", "Biological", "Biological", "Biological",
         "SeaIce", "OceanColor", "SeaIce", "OceanColor", "Oceanographic", "SST",
         "SeaIce", "Oceanographic"),
  type = c(rep("primary", 7), rep("secondary", 8)),
  relationship = c("Habitat control", "Thermal tolerance", "Food web", "Transport", 
                  "Spatial structure", "Gap-filling", "Modeling",
                  "Energy balance", "Physical-biological", "Atmospheric forcing", 
                  "Wind mixing", "Current mapping", "Front detection",
                  "Polynya control", "Topographic steering"),
  stringsAsFactors = FALSE
)

# Create igraph object
g <- graph_from_data_frame(edges, directed = TRUE, vertices = nodes)

# Set node colors based on category
node_colors <- c(
  "response" = "#E74C3C",    # Red
  "primary" = "#3498DB",      # Blue
  "secondary" = "#95A5A6",    # Gray
  "context" = "#34495E"       # Dark gray
)

# More specific colors for primary drivers
V(g)$color <- sapply(V(g)$category, function(x) {
  if (x == "response") return("#E74C3C")
  if (x == "context") return("#34495E")
  if (x == "secondary") return("#95A5A6")
  # Primary drivers get different colors
  node_name <- V(g)$name[V(g)$category == "primary"]
  return("#3498DB")
})

# Manually assign specific colors
V(g)[V(g)$name == "Biological"]$color <- "#E74C3C"  # Red
V(g)[V(g)$name == "SeaIce"]$color <- "#3498DB"      # Blue
V(g)[V(g)$name == "SST"]$color <- "#E67E22"         # Orange
V(g)[V(g)$name == "OceanColor"]$color <- "#2ECC71"  # Green
V(g)[V(g)$name == "Oceanographic"]$color <- "#9B59B6" # Purple
V(g)[V(g)$name == "Altimetry"]$color <- "#1ABC9C"   # Teal
V(g)[V(g)$name == "Meteorological"]$color <- "#95A5A6" # Gray
V(g)[V(g)$name == "Bathymetry"]$color <- "#34495E"  # Dark gray
V(g)[V(g)$name == "Reanalysis"]$color <- "#7F8C8D"  # Medium gray
V(g)[V(g)$name == "SDM"]$color <- "#D35400"         # Dark orange

# Set node sizes based on number of sources
V(g)$size <- sqrt(V(g)$sources) * 8

# Set edge attributes
E(g)$color <- ifelse(E(g)$type == "primary", "#2C3E50", "#95A5A6")
E(g)$width <- ifelse(E(g)$type == "primary", 2.5, 1.0)
E(g)$arrow.size <- ifelse(E(g)$type == "primary", 0.8, 0.5)

# Create visualization using ggraph
set.seed(42)  # For reproducible layout

p <- ggraph(g, layout = "fr") +  # Fruchterman-Reingold layout
  # Draw edges
  geom_edge_link(aes(color = type, width = type, alpha = type),
                 arrow = arrow(length = unit(3, 'mm'), type = "closed"),
                 end_cap = circle(10, 'mm'),
                 start_cap = circle(10, 'mm')) +
  scale_edge_color_manual(values = c("primary" = "#2C3E50", "secondary" = "#95A5A6"),
                         name = "Connection Type") +
  scale_edge_width_manual(values = c("primary" = 1.5, "secondary" = 0.7),
                         name = "Connection Type") +
  scale_edge_alpha_manual(values = c("primary" = 0.8, "secondary" = 0.5),
                         name = "Connection Type") +
  # Draw nodes
  geom_node_point(aes(size = sources, color = color), show.legend = FALSE) +
  scale_color_identity() +
  scale_size_continuous(range = c(15, 35)) +
  # Add node labels
  geom_node_text(aes(label = label), size = 3.5, fontface = "bold", 
                color = "black", repel = FALSE) +
  # Add title and theme
  labs(title = "Knowledge Graph: Southern Ocean Biodiversity Data Integration",
       subtitle = "Arrows show linkages between data categories for multi-source analysis",
       caption = "Node size = number of data sources | Primary linkages (bold) = direct to biological data") +
  theme_graph(base_family = "sans") +
  theme(plot.title = element_text(size = 16, face = "bold", hjust = 0.5),
        plot.subtitle = element_text(size = 11, hjust = 0.5),
        plot.caption = element_text(size = 9, hjust = 0.5),
        legend.position = "bottom",
        plot.background = element_rect(fill = "white", color = NA),
        panel.background = element_rect(fill = "white", color = NA))

# Save plot
output_file <- "data_models/knowledge_graph_visualization.png"
ggsave(output_file, p, width = 14, height = 10, dpi = 300, bg = "white")
cat(sprintf("✓ Knowledge graph saved to: %s\n", output_file))

# Also save PDF version
pdf_file <- "data_models/knowledge_graph_visualization.pdf"
ggsave(pdf_file, p, width = 14, height = 10, bg = "white")
cat(sprintf("✓ PDF version saved to: %s\n", pdf_file))

# Create alternative circular layout
p_circular <- ggraph(g, layout = "circle") +
  geom_edge_arc(aes(color = type, width = type, alpha = type),
                arrow = arrow(length = unit(3, 'mm'), type = "closed"),
                end_cap = circle(8, 'mm'),
                start_cap = circle(8, 'mm'),
                strength = 0.3) +
  scale_edge_color_manual(values = c("primary" = "#2C3E50", "secondary" = "#95A5A6"),
                         name = "Connection Type") +
  scale_edge_width_manual(values = c("primary" = 1.5, "secondary" = 0.7),
                         name = "Connection Type") +
  scale_edge_alpha_manual(values = c("primary" = 0.8, "secondary" = 0.5),
                         name = "Connection Type") +
  geom_node_point(aes(size = sources, color = color), show.legend = FALSE) +
  scale_color_identity() +
  scale_size_continuous(range = c(15, 35)) +
  geom_node_text(aes(label = label), size = 3.5, fontface = "bold", 
                color = "black", repel = FALSE) +
  labs(title = "Knowledge Graph: Southern Ocean Biodiversity Data Integration (Circular Layout)",
       subtitle = "Biological Data at center with connections to environmental drivers",
       caption = "Node size = number of data sources | Primary linkages = direct to biological data") +
  theme_graph(base_family = "sans") +
  theme(plot.title = element_text(size = 16, face = "bold", hjust = 0.5),
        plot.subtitle = element_text(size = 11, hjust = 0.5),
        plot.caption = element_text(size = 9, hjust = 0.5),
        legend.position = "bottom",
        plot.background = element_rect(fill = "white", color = NA),
        panel.background = element_rect(fill = "white", color = NA))

circular_file <- "data_models/knowledge_graph_circular.png"
ggsave(circular_file, p_circular, width = 14, height = 14, dpi = 300, bg = "white")
cat(sprintf("✓ Circular layout saved to: %s\n", circular_file))

# Print summary
cat("\n=== Knowledge Graph Statistics ===\n")
cat(sprintf("Nodes: %d data categories\n", vcount(g)))
cat(sprintf("Edges: %d linkages\n", ecount(g)))
cat(sprintf("  - Primary (to Biological): %d\n", sum(E(g)$type == "primary")))
cat(sprintf("  - Secondary (physical coupling): %d\n", sum(E(g)$type == "secondary")))

cat("\nConnections to Biological Data:\n")
bio_edges <- incident(g, V(g)[V(g)$name == "Biological"], mode = "in")
for (e in bio_edges) {
  from_node <- ends(g, e)[1]
  rel <- E(g)[e]$relationship
  cat(sprintf("  %s → %s\n", V(g)[from_node]$label, rel))
}

cat("\n✓ Visualization complete!\n")
cat("\nGenerated files:\n")
cat("  1. knowledge_graph_visualization.png (force-directed layout)\n")
cat("  2. knowledge_graph_visualization.pdf (vector format)\n")
cat("  3. knowledge_graph_circular.png (circular layout)\n")
