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

    def __init__(self, cities=[]):
        self.setCities(cities)

    # GETTERS AND SETTERS
    def getCities(self):
        return self.__cities

    def setCities(self, cities):
        self.__cities = cities