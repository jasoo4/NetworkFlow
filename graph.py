import networkx as nx


class FlowNetwork:
    def __init__(self):
        
        self.graph = nx.DiGraph()

def add_edge(self, u, v, capacity):
        self.graph.add_edge(u, v, capacity=capacity, flow=0)

def get_neighbors(self,node):
     self.graph.neighbors(node)

def get_capacity(self, u, v):
    """Get capacity of edge u->v"""
    return self.graph[u][v]['capacity']
    
def get_flow(self, u, v):
    """Get current flow on edge u->v"""
    return self.graph[u][v]['flow']