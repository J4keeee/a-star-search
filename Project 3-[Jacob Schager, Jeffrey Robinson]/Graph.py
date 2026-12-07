from Node import Node
from Edge import Edge

class Graph:
    """
    Graph of cities (nodes) and their roads (edges)
    - How are nodes and edges represented
    - What data is availible for searching
    Graph example
        nodes: 0, 1, 2, 3, 4
        edges: (0, 1) (2, 3) (4, 3) --- (src, dest) or even (src, dest, cost)
    """
    __cities = None
    __roads = None

    def __init__(self, cities:list[Node]=None, roads:dict[str, Edge]=None) -> None:
        if roads is None:
            roads = []
        if cities is None:
            cities = {}
        self.setCities(cities)
        self.setRoads(roads)

    # HELPERS
    def addCity(self, city: Node) -> Node:
        """Add a city to the list of cities in the graph and return it.

        Args:
            city: The city/node to be added into the graph.

        Returns:
            The city/node which has been added to the graph.
        """
        cities = self.getCities()
        key = city.getCity()
        if key not in cities:
            cities[key] = city
        return cities[key]

    def addRoad(self, road:Edge) -> Edge:
        """Add a road/edge with a source and destination city/node to the graph, and return the added road.

         Args:
             road: The road/edge to be added into the graph.

         Returns:
             The road/edge which has been added to the graph.
         """
        src = self.addCity(road.getSource())
        dest = self.addCity(road.getDestination())
        road.setSource(src)
        road.setDestination(dest)
        self.getRoads().append(road)
        src.addRoad(road)
        dest.addRoad(road)
        return road

    def findCity(self, city:str) -> Node:
        return self.getCities().get(city)

    def findNeighbors(self, city:Node) -> (Node, Edge):
        return [(road.findOtherEnd(city), road) for road in city.getRoads()]

    # GETTERS AND SETTERS
    def getCities(self) -> dict[str, Node]:
        return self.__cities

    def getRoads(self) -> list[Edge]:
        return self.__roads

    def setCities(self, cities:dict[str, Node] | None) -> None:
        self.__cities = cities

    def setRoads(self, roads:list[Edge] | None) -> None:
        self.__roads = roads

    def __str__(self) -> str:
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