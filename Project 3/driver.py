import csv

from edge import Edge
from node import Node
from graph import Graph
import os
import math

def main():
    graph = Graph()

    # Build the cities
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"data/cities.csv"), "r") as f:
        cities = csv.DictReader(f)
        for city in cities:
            # Build a temp node and append to the graph
            state = city.get("state")
            city_name = city.get("city")
            lat = float(city.get("lat"))
            long = float(city.get("long"))
            n1 = Node(state=state, city=city_name, lat=lat, long=long)

            graph.addCity(n1)

    # Build the roads
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"data/roads.csv"), "r") as f:
        roads = csv.DictReader(f)
        for road in roads:
            # Build a temp edge and append to the graph
            road_name = road.get("road")
            city_1 = road.get("city_1")
            city_2 = road.get("city_2")
            distance = float(road.get("miles"))
            time = int(road.get("minutes"))

            src = graph.findCity(city_1)
            dest = graph.findCity(city_2)
            if src is None or dest is None:
                print(f"Warning: skipping {road_name} ({city_1!r} - {city_2!r}), city not found")
                continue
            e1 = Edge(road_name=road_name, src=src, dest=dest, distance=distance, travel_time=time)

            graph.addRoad(e1)

    a_star_search(graph, "Midland", "Yankton")

def a_star_search(graph, root, destination):
    root_node = graph.findCity(root)
    destination_node = graph.findCity(destination)

    print(f"The root node is {root_node}")

    populate_graph(graph, root_node, destination_node)
    print(graph)

    current_node = root




def populate_graph(graph:Graph, root: Node, destination: Node):
    for city in graph.getCities().values():
        if city is not root:
            city.setG(math.inf)
        else:
            city.setG(0)

        city.calculateHeuristic(destination.getLattitude(), destination.getLongitude())
        city.setF(city.getHeuristic() + city.getG())




if __name__ == "__main__":
    main()