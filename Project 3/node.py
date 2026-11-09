
class Node:
    """
    Representation of cities and all roads connecting to the city
    - What data does cities need access to?
    """
    __city = None
    __roads = None

    def __init__(self, city="", roads=[]):
        self.setCity(city)
        self.setRoads(roads)

    # HELPERS
    def addRoad(self, road):
        roads = self.getRoads
        roads.append(road)
        self.setRoads(roads)

    # GETTERS AND SETTERS
    def getCity(self):
        return self.__city

    def getRoads(self):
        return self.__roads

    def setCity(self, city):
        self.__city = city

    def setRoads(self, roads):
        self.__roads = roads