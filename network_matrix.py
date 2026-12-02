import networkx as nx
import matplotlib.pyplot as plt
import numpy as np

np.random.seed(50)

network_matrix = np.random.randint(2, size = (30,30))
#print(network_matrix)
network_graph = nx.from_numpy_array(network_matrix)
nx.draw_networkx(network_graph)
plt.show()





