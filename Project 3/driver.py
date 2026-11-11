import csv

from edge import Edge
from node import Node
from graph import Graph

def main():
    # Build the roads
    roads_list = []
    with open("Project 3/data/roads.csv", "r") as f:
        roads = csv.DictReader(f)
        for road in roads:
            # Build a temp edge and append to list
            road_name = road.get("road")
            parents = (road.get("city_1"), road.get("city_2"))
            distance = road.get("miles")
            e1 = Edge(road_name=road_name, parents=parents, distance=distance)

            roads_list.append(e1)

    # Build the cities
    cities_list = []
    with open("Project 3/data/cities.csv", "r") as f:
        cities = csv.DictReader(f)
        for city in cities:
            # Build a temp node and append to list
            state = city.get("state")
            city_name = city.get("city")
            lat = city.get("lat")
            long = city.get("long")
            n1 = Node(state=state, city=city_name, lat=lat, long=long)

            cities_list.append(n1)

    for i in range(len(roads_list)):
        print(roads_list[i])

    for i in range(len(cities_list)):
        print(cities_list[i])

if __name__ == "__main__":
    main()