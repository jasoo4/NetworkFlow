import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

st.title("Ford-Fulkerson Visualizer")

# Streamlit input widget instead of input()
num_nodes = st.number_input("Number of nodes (2-10):", min_value=2, max_value=10, value=4)

# Let user add edges with capacities
st.subheader("Add Edges")
col1, col2, col3 = st.columns(3)
with col1:
    source = st.number_input("From node:", min_value=1, max_value=num_nodes, value=1)
with col2:
    target = st.number_input("To node:", min_value=1, max_value=num_nodes, value=2)
with col3:
    capacity = st.number_input("Capacity:", min_value=1, value=10)

# Create graph
G = nx.DiGraph()
G.add_nodes_from(range(1, num_nodes + 1))

if st.button("Add Edge"):
    G.add_edge(source, target, capacity=capacity)

# Display graph
st.subheader("Current Graph")
fig, ax = plt.subplots()
nx.draw(G, with_labels=True, node_color="lightblue", node_size=1000, font_size=16, arrows=True, ax=ax)
st.pyplot(fig)  # Use st.pyplot() instead of plt.show()