# =============================================================================
# MIS Network Optimization Project
# Topic: Cybersecurity Attack-Path Analysis
# Algorithm: Dijkstra's Shortest Path
# Author: [Your Name]
# Date: 2025
# =============================================================================
# OBJECTIVE:
#   Model a corporate network as a weighted directed graph, then use Dijkstra's
#   algorithm to find the path of LEAST resistance an attacker could exploit
#   to reach the Main Database from an External Network entry point.
# =============================================================================

# --- 1. IMPORT REQUIRED LIBRARIES ---
import os                        # For creating directories and file paths
import pandas as pd              # For reading and handling CSV data
import networkx as nx            # For building and analyzing the network graph
import matplotlib                # Core matplotlib import (backend config below)
matplotlib.use('Agg')            # Use non-interactive backend (saves files without a display window)
import matplotlib.pyplot as plt  # For drawing and saving the network visualization
import matplotlib.patches as mpatches  # For creating custom legend entries

# --- 2. DEFINE FILE PATHS ---
# Using os.path to build paths that work on any operating system (Windows/Mac/Linux)
BASE_DIR   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # Project root directory
DATA_PATH  = os.path.join(BASE_DIR, 'data', 'network_data.csv')           # Input CSV path
OUTPUT_DIR = os.path.join(BASE_DIR, 'results')                            # Output folder
TXT_OUTPUT = os.path.join(OUTPUT_DIR, 'solution_output.txt')              # Text results file
IMG_OUTPUT = os.path.join(OUTPUT_DIR, 'network_visualization.png')        # Graph image file

# Create the results directory if it doesn't already exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# =============================================================================
# --- 3. LOAD NETWORK DATA FROM CSV ---
# =============================================================================
print("Loading network data from CSV...")

# Read the CSV file into a pandas DataFrame
# Each row represents a directed edge: source → target with a difficulty_score
df = pd.read_csv(DATA_PATH)

# Display the loaded data so the user can verify it looks correct
print(f"  Loaded {len(df)} edges from '{DATA_PATH}'")
print(df.to_string(index=False))
print()

# =============================================================================
# --- 4. BUILD THE DIRECTED WEIGHTED GRAPH ---
# =============================================================================
print("Building network graph...")

# Create a Directed Graph (DiGraph) — edges have a direction (attacker moves one way)
# A directed graph means: Web_Server → Internal_Network ≠ Internal_Network → Web_Server
G = nx.DiGraph()

# Iterate over each row in the DataFrame and add it as a weighted edge to the graph
# 'difficulty_score' is stored as the 'weight' attribute on each edge
for _, row in df.iterrows():
    G.add_edge(
        row['source'],           # The node the attacker is coming FROM
        row['target'],           # The node the attacker is going TO
        weight=row['difficulty_score']  # How hard it is to breach this link (lower = easier)
    )

# Report the graph structure to the console
print(f"  Graph created with {G.number_of_nodes()} nodes and {G.number_of_edges()} edges.")
print(f"  Nodes: {list(G.nodes())}")
print()

# =============================================================================
# --- 5. DEFINE SOURCE AND TARGET NODES ---
# =============================================================================

# The attacker's entry point (starting node)
SOURCE_NODE = 'External_Network'

# The attacker's goal — the most valuable asset to breach
TARGET_NODE = 'Database_Server'

# =============================================================================
# --- 6. RUN DIJKSTRA'S ALGORITHM ---
# =============================================================================
print(f"Running Dijkstra's Algorithm from '{SOURCE_NODE}' to '{TARGET_NODE}'...")

# nx.dijkstra_path() returns the ordered list of nodes in the shortest (least-difficult) path
# 'weight' tells NetworkX to use the 'weight' edge attribute as the cost
critical_path = nx.dijkstra_path(G, source=SOURCE_NODE, target=TARGET_NODE, weight='weight')

# nx.dijkstra_path_length() returns the total accumulated weight of that path
total_difficulty = nx.dijkstra_path_length(G, source=SOURCE_NODE, target=TARGET_NODE, weight='weight')

# Format the path as a human-readable arrow string: A → B → C → D
path_string = " → ".join(critical_path)

# Print results to the console
print(f"\n  ✅ Critical Attack Path Found!")
print(f"  Path : {path_string}")
print(f"  Total Difficulty Score: {total_difficulty}")
print()

# =============================================================================
# --- 7. SAVE RESULTS TO TEXT FILE ---
# =============================================================================
print(f"Saving results to '{TXT_OUTPUT}'...")

# Open the output file in write mode ('w') — creates the file if it doesn't exist
with open(TXT_OUTPUT, 'w') as f:
    f.write("=" * 60 + "\n")
    f.write("  CYBERSECURITY ATTACK-PATH ANALYSIS — RESULTS\n")
    f.write("  Algorithm: Dijkstra's Shortest Path\n")
    f.write("=" * 60 + "\n\n")

    f.write(f"Source Node   : {SOURCE_NODE}\n")
    f.write(f"Target Node   : {TARGET_NODE}\n\n")

    f.write("CRITICAL ATTACK PATH (Least Resistance):\n")
    f.write(f"  {path_string}\n\n")

    f.write(f"TOTAL DIFFICULTY SCORE : {total_difficulty}\n")
    f.write("(Lower score = easier for attacker to traverse)\n\n")

    # Also write the edge-by-edge breakdown of the chosen path
    f.write("STEP-BY-STEP EDGE BREAKDOWN:\n")
    for i in range(len(critical_path) - 1):
        # Get the weight of each consecutive pair of nodes in the critical path
        edge_src = critical_path[i]
        edge_tgt = critical_path[i + 1]
        edge_wt  = G[edge_src][edge_tgt]['weight']
        f.write(f"  Step {i+1}: {edge_src} → {edge_tgt}  (Difficulty: {edge_wt})\n")

    f.write("\n" + "=" * 60 + "\n")
    f.write("End of Report\n")

print("  Results saved successfully.\n")

# =============================================================================
# --- 8. VISUALIZE THE NETWORK GRAPH ---
# =============================================================================
print(f"Generating network visualization...")

# Set up the matplotlib figure and axes
fig, ax = plt.subplots(figsize=(14, 9))
ax.set_facecolor('#1a1a2e')       # Dark navy background for a cybersecurity aesthetic
fig.patch.set_facecolor('#1a1a2e')

# Use spring_layout to automatically position nodes in a visually appealing way
# 'seed' ensures the layout is reproducible (same positions every run)
# 'k' controls the spacing between nodes — higher = more spread out
pos = nx.spring_layout(G, seed=42, k=2.5)

# --- Identify edge categories for coloring ---

# Build a list of edges that are part of the critical attack path
# zip(critical_path, critical_path[1:]) pairs consecutive nodes: [(A,B), (B,C), (C,D)]
critical_edges = list(zip(critical_path, critical_path[:-1]))
# Note: also include forward direction
critical_edges_set = set(zip(critical_path, critical_path[1:]))

# Separate all graph edges into 'critical' vs 'normal'
normal_edges   = [(u, v) for u, v in G.edges() if (u, v) not in critical_edges_set]
attack_edges   = [(u, v) for u, v in G.edges() if (u, v) in critical_edges_set]

# --- Draw Normal (non-critical) edges in grey ---
nx.draw_networkx_edges(
    G, pos,
    edgelist=normal_edges,
    edge_color='#5c6e8a',         # Muted steel blue/grey
    arrows=True,
    arrowsize=20,
    width=1.5,
    alpha=0.6,
    ax=ax,
    connectionstyle='arc3,rad=0.1'  # Slight curve to distinguish overlapping edges
)

# --- Draw Critical Attack Path edges in bright red ---
nx.draw_networkx_edges(
    G, pos,
    edgelist=attack_edges,
    edge_color='#ff3333',         # Bright red for danger/alert
    arrows=True,
    arrowsize=30,
    width=4.0,                    # Thicker to stand out clearly
    alpha=0.95,
    ax=ax,
    connectionstyle='arc3,rad=0.1'
)

# --- Color-code nodes ---
# Nodes on the critical path get a distinct warning color; all others get default blue

node_colors = []
node_sizes  = []
for node in G.nodes():
    if node == SOURCE_NODE:
        node_colors.append('#ff9900')   # Orange = entry point / external threat
        node_sizes.append(2200)
    elif node == TARGET_NODE:
        node_colors.append('#cc0000')   # Dark red = high-value target (database)
        node_sizes.append(2400)
    elif node in critical_path:
        node_colors.append('#ff6666')   # Light red = compromised intermediate node
        node_sizes.append(1800)
    else:
        node_colors.append('#2a6496')   # Blue = uncompromised node
        node_sizes.append(1600)

# Draw the nodes themselves
nx.draw_networkx_nodes(
    G, pos,
    node_color=node_colors,
    node_size=node_sizes,
    ax=ax,
    edgecolors='white',           # White border for contrast
    linewidths=2
)

# --- Draw node labels (names) ---
# Replace underscores with newlines for better readability in tight layouts
node_labels = {n: n.replace('_', '\n') for n in G.nodes()}
nx.draw_networkx_labels(
    G, pos,
    labels=node_labels,
    font_size=7.5,
    font_color='white',
    font_weight='bold',
    ax=ax
)

# --- Draw edge weight labels ---
# Show the difficulty score on each edge
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(
    G, pos,
    edge_labels=edge_labels,
    font_size=8,
    font_color='#f0e68c',         # Khaki/yellow — readable on dark background
    bbox=dict(boxstyle='round,pad=0.2', fc='#1a1a2e', alpha=0.6),
    ax=ax
)

# --- Add title and annotations ---
ax.set_title(
    "Cybersecurity Attack-Path Analysis\nCritical Path (Dijkstra's Algorithm) — Highlighted in Red",
    color='white',
    fontsize=14,
    fontweight='bold',
    pad=15
)

# Add a text box showing the result summary directly on the chart
summary_text = (
    f"Critical Path: {path_string}\n"
    f"Total Difficulty Score: {total_difficulty}  (lower = easier to exploit)"
)
ax.text(
    0.5, -0.04,                   # Position: horizontally centered, just below the graph
    summary_text,
    transform=ax.transAxes,
    ha='center', va='top',
    fontsize=9,
    color='#ff9999',
    bbox=dict(boxstyle='round', facecolor='#2d2d44', alpha=0.8)
)

# --- Build a legend ---
legend_handles = [
    mpatches.Patch(color='#ff9900', label='Entry Point (External Network)'),
    mpatches.Patch(color='#cc0000', label='Target (Database Server)'),
    mpatches.Patch(color='#ff6666', label='Compromised Node (on Attack Path)'),
    mpatches.Patch(color='#2a6496', label='Safe Node'),
    mpatches.Patch(color='#ff3333', label='Critical Attack Path'),
    mpatches.Patch(color='#5c6e8a', label='Normal Network Link'),
]
ax.legend(
    handles=legend_handles,
    loc='upper left',
    fontsize=8,
    facecolor='#2d2d44',
    edgecolor='grey',
    labelcolor='white'
)

# Remove the axis ticks/borders for a cleaner look
ax.axis('off')
plt.tight_layout()

# Save the figure to file at high resolution
plt.savefig(IMG_OUTPUT, dpi=180, bbox_inches='tight', facecolor=fig.get_facecolor())
plt.close()  # Close the figure to free memory

print(f"  Visualization saved to '{IMG_OUTPUT}'\n")

# =============================================================================
# --- 9. FINAL SUMMARY TO CONSOLE ---
# =============================================================================
print("=" * 60)
print("  ANALYSIS COMPLETE")
print("=" * 60)
print(f"  Critical Attack Path : {path_string}")
print(f"  Total Difficulty     : {total_difficulty}")
print(f"  Text Report          : {TXT_OUTPUT}")
print(f"  Graph Image          : {IMG_OUTPUT}")
print("=" * 60)
