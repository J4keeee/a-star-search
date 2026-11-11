
class Node:
    """
    Representation of cities and all roads connecting to the city
    - What data does cities need access to?
    """
    __city = None
    __lat = None
    __long = None
    __roads = None

    def __init__(self, city="", lat=-1, long=-1, roads=[]):
        self.setCity(city)
        self.setLattitude(lat)
        self.setLongitude(long)
        self.setRoads(roads)

    # HELPERS
    def addRoad(self, road):
        roads = self.getRoads
        roads.append(road)
        self.setRoads(roads)

    # GETTERS AND SETTERS
    def getCity(self):
        return self.__city

    def getLattitde(self):
        return self.__lat

    def getLongitude(self):
        return self.__long

    def getRoads(self):
        return self.__roads

    def setCity(self, city):
        self.__city = city

    def setLattitude(self, lat):
        self.__lat = lat

    def setLongitude(self, long):
        self.__long = long

    def setRoads(self, roads):
        self.__roads = roads