from node import Node
from edge import Edge

class Graph:
    """
    Graph of cities (nodes) and their roads (edges)
    - How are nodes and edges represented
    - What data is availible for searching
    Graph example
        nodes: 0, 1, 2, 3, 4
        edges: (0, 1) (2, 3) (4, 3) --- (src, dest) or even (src, dest, cost)

    Eventually g, f, and h need to be somewhere for A*
    """
    __cities = None
    __roads = None

    def __init__(self, cities={}, roads=[]):
        self.setCities(cities)
        self.setRoads(roads)

    # HELPERS
    def addCity(self, node):
        cities = self.getCities()
        key = node.getCity()
        if key not in cities:
            cities[key] = node
        return cities[key]

    def addRoad(self, edge):
        src = self.addCity(edge.getSource())
        dest = self.addCity(edge.getDestination())
        edge.setSource(src)
        edge.setDestination(dest)
        self.getRoads().append(edge)
        src.addRoad(edge)
        dest.addRoad(edge)
        return edge

    def findCity(self, city):
        return self.getCities().get(city)

    def findNeighbors(self, node):
        return [(road.findOtherEnd(node), road) for road in node.getRoads()]

    # GETTERS AND SETTERS
    def getCities(self):
        return self.__cities

    def getRoads(self):
        return self.__roads

    def setCities(self, cities):
        self.__cities = cities

    def setRoads(self, roads):
        self.__roads = roads

    def __str__(self):
        cities = self.getCities()
        roads = self.getRoads()
        output = f"Graph: {len(cities)} cities, {len(roads)} roads\n"

        for city in cities.values():
            output += f"\n{city.getCity()}, {city.getState()} ({city.getLattitude()}, {city.getLongitude()})\n"
            if not city.getRoads():
                output += "\t(no roads)\n"
            for road in city.getRoads():
                other = road.findOtherEnd(city)
                output += f"\t-> {other.getCity()}, {other.getState()} via {road.getRoadName()} ({road.getDistance()} mi - {road.getTravelTime()} min)\n"

        return output