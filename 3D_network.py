import networkx as nx
import matplotlib.pyplot as plt
import random as rnd


class Network:
    def __init__(self, warehouses, petrol_stations, shops, restricted_sets):
        self.warehouses = warehouses
        self.petrol_stations = petrol_stations
        self.shops = shops
        self.restricted_sets = set(map(tuple,restricted_sets))
        self.graph = nx.Graph()

    def is_restricted_set(self,restricted_connection):
        return tuple(restricted_connection) in self.restricted_sets
    def create_combination(self):
        network = []
        for shop in self.shops:
            valid_pairs = [(warehouse, petrol_station) for warehouse in self.warehouses for petrol_station in self.petrol_stations
            if not self.is_restricted_set((warehouse, petrol_station, shop))
            ]

            if not valid_pairs:
                pass
            warehouse, petrol_station = rnd.choice(valid_pairs)
            distance = round(rnd.uniform(2.5, 100), 3)
            network.append((warehouse, petrol_station, shop, distance))
        return network

    def create_network(self,connections):
        for warehouse, petrol_station, shop, distance in connections:
            self.graph.add_edge(warehouse,shop, petrol_station = petrol_station, distance = distance)
            self.graph.add_edge(petrol_station, warehouse, shop = shop, distance = distance)
            self.graph.add_edge(shop, petrol_station, warehouse = warehouse, distance = distance)
        return self.graph

    def network_visualization(self,network):
        fig = plt.figure(figsize=(12,10))
        ax = fig.add_subplot(111, projection = "3d")
        pos = nx.spring_layout(network, dim = 3, seed = 42, k = 2, iterations = 100, scale = 8)
        #nx.draw(network, pos = pos, ax = ax)

        for node, (x,y,z) in pos.items():
            if "warehouse" in str(node):
                color = "red"
            elif "petrol" in str(node):
                color = "blue"
            else:
                color = "green"
            ax.scatter(x, y, z, c = color, s =100)
            ax.text(x, y, z, str(node), fontsize = 9)
        for u,v,data in network.edges(data = True):
            x = [pos[u][0], pos[v][0]]
            y = [pos[u][1], pos[v][1]]
            z = [pos[u][2], pos[v][2]]
            ax.plot(x, y, z, color = "grey", alpha = 0.3, linewidth = 2)
        ax.set_xlim(-6, 6)
        ax.set_ylim(-6, 6)
        ax.set_zlim(-6, 6)
        ax.set_box_aspect((2, 2, 2))
        ax.set_title("3D Distribution Network")
        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.set_zlabel("Z")
        plt.show()


if "__main__" == __name__:
    warehouses = [f"warehouse{i}" for i in range(1, 11)]
    petrol_stations = [f"petrol_station{i}" for i in range(1, 4)]
    shops = [f"shop{i}" for i in range(1, 23)]
    restricted_nodes = []
    for _ in range(1, 6):
        storage = rnd.choice(warehouses)
        fill_station = rnd.choice(petrol_stations)
        selling_point = rnd.choice(shops)
        restricted = [storage, fill_station, selling_point]
        restricted_nodes.append(restricted)

    start = Network(warehouses, petrol_stations, shops, restricted_nodes)
    combination = start.create_combination()
    network = start.create_network(combination)
    start.network_visualization(network)