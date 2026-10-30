class Graph:
    __cities = None

    def __init__(self, cities=[]):
        self.setCities(cities)

    # GETTERS AND SETTERS
    def getCities(self):
        return self.__cities

    def setCities(self, cities):
        self.__cities = cities