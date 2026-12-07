import csv
import heapq

from Graph import Graph
from Edge import Edge
from Node import Node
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

    path = a_star_search(graph, "Jamestown", "Brookings")

    print("*******************************************")
    print("Printing Correct path...")
    travel_time = 0
    travel_distance = 0
    for i in range(len(path)):
        if path[i] != path[-1]:
            connecting_road = path[i].getConnectingRoad(path[i+1])
            road_distance = connecting_road.getDistance()
            travel_distance += road_distance
            road_time = connecting_road.getTravelTime()
            travel_time += road_time
            print(f"Take {connecting_road.getRoadName()} from {path[i].getCity()} to {path[i+1].getCity()} -> Distance:{road_distance}, Time: {road_time}")

        else:
            print(f"Travel stats - Time taken: {round(travel_time/60, 2)} hrs, Distance Traveled: {travel_distance}")
    print("*******************************************")


def a_star_search(graph, root, destination, criteria="time"):
    """The A* search algorithm which finds the shortest path from the source to the destination"""
    root_node = graph.findCity(root)
    destination_node = graph.findCity(destination)

    print(f"The root node is {root_node}")

    populate_graph(graph, root_node, destination_node)
    print(graph)

    current_node = root_node
    queue = []

    while current_node != destination_node:
        for neighbor in graph.findNeighbors(current_node):
            neighbor_node = neighbor[0]
            connecting_road = neighbor[1]

            if criteria == "distance":
                road_cost = connecting_road.getDistance()
            else:
                road_cost = connecting_road.getTravelTime()
            g_cost = current_node.getG() + road_cost

            if g_cost < neighbor_node.getG():
                neighbor_node.setParent(current_node)
                neighbor_node.setG(g_cost)
                neighbor_node.setF(neighbor_node.getHeuristic() + neighbor_node.getG())

                insert_into_queue(queue, neighbor_node)

        current_node = queue.pop(0)

    path = reconstruct_path(destination_node)

    return path


def populate_graph(graph:Graph, root: Node, destination: Node):
    for city in graph.getCities().values():
        if city != root:
            city.setG(math.inf)
        else:
            city.setG(0)

        city.calculateHeuristic(destination.getLattitude(), destination.getLongitude())
        city.setF(city.getHeuristic() + city.getG())


def insert_into_queue(queue, neighbor_node):
    if neighbor_node in queue:
        queue.remove(neighbor_node)
    inserted = False
    current_index = 0
    queue_len = len(queue)
    while not inserted:
        if current_index != queue_len:
            if neighbor_node.getF() < queue[current_index].getF():
                queue.insert(current_index, neighbor_node)
                inserted = True
            else:
                current_index += 1
        else:
            queue.append(neighbor_node)
            inserted = True


def reconstruct_path(destination_node):
    current_node = destination_node
    path = []

    while current_node is not None:
        path.append(current_node)
        current_node = current_node.getParent()

    path.reverse()

    return path


if __name__ == "__main__":
    main()