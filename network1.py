import random
import networkx as nx
import matplotlib.pyplot as plt

random.seed(40)

class Network:
    def __init__(self,warehouses,petrol_stations,shops,restricted_set):
        self.warehouses = warehouses
        self.petrol_stations = petrol_stations
        self.shops = shops
        self.restricted_set = set(map(tuple, restricted_set))
    """
    def is_valid_connection(self,connection):
        connection_items = frozenset(connection[:3])
        for restriction in self.restricted_set:
            if restriction.issubset(connection_items):
                return False

        return True
    """
    def is_restricted(self, restricted_connection):
        return tuple(restricted_connection) in self.restricted_set
    def create_combination(self):
        connections = []
        for shop in self.shops:
            valid_pairs = [
                (warehouse,petrol_station) for warehouse in self.warehouses for petrol_station in self.petrol_stations
                if not self.is_restricted((warehouse,shop, petrol_station))
            ]
            if not valid_pairs:
                pass
            warehouse, petrol_station = random.choice(valid_pairs)
            distance = round(random.uniform(2.5,100),2)
            connections.append((warehouse, petrol_station,shop ,distance))

        return connections

    def create_network(self,connections):
        network = nx.MultiGraph()
        for warehouse, petrol_station, shop, distance in connections:
            network.add_edge(warehouse,shop, petrol_station= petrol_station, distance = distance)
            network.add_edge(petrol_station, warehouse,petrol_station = petrol_station, distance = distance)
            network.add_edge(shop, petrol_station, warehouse=warehouse, distance = distance)
        return network
    """
    def create_network(self, connections):
        network = nx.MultiGraph()

        # Add warehouse, petrol station and shop connections
        for warehouse, petrol_station, shop, distance in connections:
            network.add_edge(
                warehouse, petrol_station,
                distance=distance
            )
            network.add_edge(
                petrol_station, shop,
                distance=distance
            )

        # Link shops that share a warehouse or petrol station
        for i in range(len(connections)):
            warehouse1, station1, shop1, distance1 = connections[i]

            for j in range(i + 1, len(connections)):
                warehouse2, station2, shop2, distance2 = connections[j]

                if warehouse1 == warehouse2 or station1 == station2:
                    network.add_edge(shop1, shop2)

        return network
    """

if "__main__" == __name__:
    storage_facilities = [f"Warehouse {i}" for i in range(1, 11)]
    stations = [f"PetrolStation {i}"for i in range(1, 21)]
    selling_points = [f"Shop{i}" for i in range(1, 200)]
    restricted_points = []

    for i in range(1,14):
        warehouse = random.choice(storage_facilities)
        petrol_station = random.choice(stations)
        shop = random.choice(selling_points)
        restriction = [warehouse,shop, petrol_station]
        restricted_points.append(restriction)

    #restricted_points = list(map(tuple, restricted_points))
    start = Network(storage_facilities, stations, selling_points, restricted_points)
    combinations = start.create_combination()
    network = start.create_network(combinations)
    degrees = dict(network.degree())
    node_sizes = [
        100 + degrees[node] * 100
        for node in network.nodes()
    ]
    plt.figure(figsize = (18,10))
    pos = nx.spring_layout(network)
    nx.draw(network,pos = pos)
    plt.show()

