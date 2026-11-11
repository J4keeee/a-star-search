import csv

from edge import Edge
from node import Node
from graph import Graph

def main():
    # Build the roads

    # Build the cities
    cities_list = []
    with open("Project 3/data/cities.csv", "r") as f:
        cities = csv.DictReader(f)
        for city in cities:
            # Build a temp node and append to list
            state = city.get("state")
            name = city.get("city")
            lat = city.get("lat")
            long = city.get("long")
            n1 = Node(state=state, city=name, lat=lat, long=long)

            cities_list.append(n1)

    for i in range(len(cities_list)):
        print(cities_list[i])

if __name__ == "__main__":
    main()