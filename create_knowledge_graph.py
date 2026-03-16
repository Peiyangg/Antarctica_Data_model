#!/usr/bin/env python3
"""
Generate Knowledge Graph for Southern Ocean Biodiversity Data Integration
Shows how different data categories link together for analysis
"""

import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.patches import FancyBboxPatch
import matplotlib.patches as mpatches

# Create directed graph
G = nx.DiGraph()

# Define nodes with categories
nodes = {
    # Response variables (what we're studying)
    'Biological Data\n(6 sources)': {'category': 'response', 'color': '#E74C3C'},
    
    # Primary drivers (direct environmental controls)
    'Sea Ice\n(20 sources)': {'category': 'primary', 'color': '#3498DB'},
    'SST\n(10 sources)': {'category': 'primary', 'color': '#E67E22'},
    'Ocean Color\n(11 sources)': {'category': 'primary', 'color': '#2ECC71'},
    'Oceanographic\n(9 sources)': {'category': 'primary', 'color': '#9B59B6'},
    
    # Secondary drivers (indirect/supporting)
    'Altimetry\n(7 sources)': {'category': 'secondary', 'color': '#1ABC9C'},
    'Meteorological\n(1 source)': {'category': 'secondary', 'color': '#95A5A6'},
    
    # Contextual (static/reference)
    'Bathymetry\n(31 sources)': {'category': 'context', 'color': '#34495E'},
    'Reanalysis\n(3 sources)': {'category': 'context', 'color': '#7F8C8D'},
    'SDM Layers\n(1 source)': {'category': 'context', 'color': '#D35400'}
}

# Add nodes to graph
for node, attrs in nodes.items():
    G.add_node(node, **attrs)

# Define edges with relationship types
edges = [
    # PRIMARY LINKAGES (Direct to Biological)
    ('Sea Ice\n(20 sources)', 'Biological Data\n(6 sources)', 
     'Habitat control\n(ice-dependent species, krill)'),
    ('SST\n(10 sources)', 'Biological Data\n(6 sources)', 
     'Thermal tolerance\n(species distribution)'),
    ('Ocean Color\n(11 sources)', 'Biological Data\n(6 sources)', 
     'Food web\n(phytoplankton → zooplankton)'),
    ('Oceanographic\n(9 sources)', 'Biological Data\n(6 sources)', 
     'Transport & connectivity\n(currents, fronts)'),
    
    # SECONDARY LINKAGES (Physical coupling)
    ('SST\n(10 sources)', 'Sea Ice\n(20 sources)', 
     'Energy balance\n(ice formation/melt)'),
    ('SST\n(10 sources)', 'Ocean Color\n(11 sources)', 
     'Physical-biological\n(fronts, blooms)'),
    ('Meteorological\n(1 source)', 'Sea Ice\n(20 sources)', 
     'Atmospheric forcing\n(wind, temp)'),
    ('Meteorological\n(1 source)', 'Ocean Color\n(11 sources)', 
     'Wind-driven mixing\n(nutrient upwelling)'),
    ('Altimetry\n(7 sources)', 'Oceanographic\n(9 sources)', 
     'Current mapping\n(SSH → geostrophy)'),
    ('Altimetry\n(7 sources)', 'SST\n(10 sources)', 
     'Front detection\n(eddies, boundaries)'),
    
    # CONTEXTUAL LINKAGES (Spatial/temporal framework)
    ('Bathymetry\n(31 sources)', 'Biological Data\n(6 sources)', 
     'Habitat structure\n(shelf, slope, seamounts)'),
    ('Bathymetry\n(31 sources)', 'Sea Ice\n(20 sources)', 
     'Polynya locations\n(bathymetric control)'),
    ('Bathymetry\n(31 sources)', 'Oceanographic\n(9 sources)', 
     'Topographic steering\n(currents over features)'),
    ('Reanalysis\n(3 sources)', 'Biological Data\n(6 sources)', 
     'Gap-filling & validation\n(long-term baseline)'),
    ('SDM Layers\n(1 source)', 'Biological Data\n(6 sources)', 
     'Integrated predictors\n(species distribution models)'),
]

# Add edges with labels
for source, target, label in edges:
    G.add_edge(source, target, label=label)

# Create figure
fig, ax = plt.subplots(figsize=(20, 16))

# Define layout - hierarchical with biological data at center
pos = {
    # Center: Response variable
    'Biological Data\n(6 sources)': (0, 0),
    
    # Inner ring: Primary drivers
    'Sea Ice\n(20 sources)': (-3, 2.5),
    'SST\n(10 sources)': (3, 2.5),
    'Ocean Color\n(11 sources)': (-3, -2.5),
    'Oceanographic\n(9 sources)': (3, -2.5),
    
    # Outer ring: Secondary & contextual
    'Altimetry\n(7 sources)': (5.5, 0),
    'Meteorological\n(1 source)': (0, 4.5),
    'Bathymetry\n(31 sources)': (-5.5, 0),
    'Reanalysis\n(3 sources)': (0, -4.5),
    'SDM Layers\n(1 source)': (-2, 0),
}

# Draw edges with different styles based on connection strength
edge_colors = []
edge_widths = []
for edge in G.edges():
    source, target = edge
    # Primary connections (to Biological) are thicker
    if target == 'Biological Data\n(6 sources)':
        edge_widths.append(3.0)
        edge_colors.append('#2C3E50')
    else:
        edge_widths.append(1.5)
        edge_colors.append('#95A5A6')

# Draw edges
nx.draw_networkx_edges(G, pos, 
                       edge_color=edge_colors,
                       width=edge_widths,
                       alpha=0.6,
                       arrowsize=20,
                       arrowstyle='->',
                       connectionstyle='arc3,rad=0.1',
                       ax=ax)

# Draw nodes
node_colors = [nodes[node]['color'] for node in G.nodes()]
nx.draw_networkx_nodes(G, pos,
                       node_color=node_colors,
                       node_size=8000,
                       alpha=0.9,
                       ax=ax)

# Draw node labels
nx.draw_networkx_labels(G, pos,
                        font_size=11,
                        font_weight='bold',
                        font_color='white',
                        ax=ax)

# Draw edge labels (relationship descriptions)
edge_labels = nx.get_edge_attributes(G, 'label')
# Only show labels for primary connections to reduce clutter
primary_edge_labels = {k: v for k, v in edge_labels.items() 
                      if k[1] == 'Biological Data\n(6 sources)'}

nx.draw_networkx_edge_labels(G, pos,
                             primary_edge_labels,
                             font_size=8,
                             font_color='#2C3E50',
                             bbox=dict(boxstyle='round,pad=0.3', 
                                      facecolor='white', 
                                      edgecolor='gray',
                                      alpha=0.8),
                             ax=ax)

# Add legend
legend_elements = [
    mpatches.Patch(color='#E74C3C', label='Response Variable (Biodiversity)', alpha=0.9),
    mpatches.Patch(color='#3498DB', label='Primary Driver (Direct Control)', alpha=0.9),
    mpatches.Patch(color='#E67E22', label='Primary Driver (Temperature)', alpha=0.9),
    mpatches.Patch(color='#2ECC71', label='Primary Driver (Productivity)', alpha=0.9),
    mpatches.Patch(color='#9B59B6', label='Primary Driver (Physical)', alpha=0.9),
    mpatches.Patch(color='#1ABC9C', label='Secondary Driver', alpha=0.9),
    mpatches.Patch(color='#95A5A6', label='Atmospheric Forcing', alpha=0.9),
    mpatches.Patch(color='#34495E', label='Spatial Context (Static)', alpha=0.9),
    mpatches.Patch(color='#7F8C8D', label='Temporal Context (Reanalysis)', alpha=0.9),
    mpatches.Patch(color='#D35400', label='Modeling Framework', alpha=0.9),
]

ax.legend(handles=legend_elements, 
         loc='upper left',
         fontsize=10,
         frameon=True,
         fancybox=True,
         shadow=True)

# Add title
plt.title('Knowledge Graph: Data Integration for Southern Ocean Biodiversity Analysis\n' +
          'Arrows show linkages for multi-source analysis',
          fontsize=16, fontweight='bold', pad=20)

# Add annotation box
textstr = ('PRIMARY LINKAGES (bold arrows): Direct environmental controls on biodiversity\n'
           'SECONDARY LINKAGES (thin arrows): Physical coupling between environmental variables\n'
           'CONTEXTUAL LINKAGES: Spatial/temporal framework for analysis\n\n'
           'Example: SO-CPR zooplankton data can be analyzed with:\n'
           '  • Sea Ice (habitat) + SST (temperature) + Ocean Color (food) + Bathymetry (location)')

props = dict(boxstyle='round', facecolor='wheat', alpha=0.3)
ax.text(0.02, 0.02, textstr, transform=ax.transAxes, fontsize=9,
        verticalalignment='bottom', bbox=props)

# Remove axes
ax.axis('off')
plt.tight_layout()

# Save figure
output_path = 'data_models/knowledge_graph_biodiversity.png'
plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
print(f"Knowledge graph saved to: {output_path}")

# Also save high-res PDF version
pdf_path = 'data_models/knowledge_graph_biodiversity.pdf'
plt.savefig(pdf_path, bbox_inches='tight', facecolor='white')
print(f"PDF version saved to: {pdf_path}")

plt.show()

# Print summary statistics
print("\n=== Knowledge Graph Statistics ===")
print(f"Total nodes: {G.number_of_nodes()}")
print(f"Total edges (linkages): {G.number_of_edges()}")
print(f"\nNode categories:")
for category in ['response', 'primary', 'secondary', 'context']:
    count = len([n for n in G.nodes() if nodes[n]['category'] == category])
    print(f"  {category.capitalize()}: {count}")

print(f"\nConnections to Biological Data:")
bio_edges = [(s, G.edges[s, 'Biological Data\n(6 sources)']['label']) 
             for s in G.predecessors('Biological Data\n(6 sources)')]
for source, relationship in bio_edges:
    print(f"  {source} → {relationship}")
