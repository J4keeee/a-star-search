import math

class Node:
    """
    Representation of cities and all roads connecting to the city
    - What data does cities need access to?
    """
    __state = None
    __city = None
    __lat = None
    __long = None
    __roads = None
    __heuristic = None
    __g = None
    __f = None
    __parent = None

    def __init__(self, state="", city="", lat=-1.0, long=-1.0, roads=None, parent=None):
        self.setState(state)
        self.setCity(city)
        self.setLattitude(lat)
        self.setLongitude(long)
        self.setRoads(roads if roads is not None else [])
        self.setParent(parent)

    # HELPERS
    def addRoad(self, road):
        self.getRoads().append(road)

    def getConnectingRoad(self, otherNode):
        for road in self.getRoads():

            if otherNode is not None:
                for neighborRoad in otherNode.getRoads():
                    if road == neighborRoad:
                        return road
            else:
                return None

    def calculateHeuristic(self, dest_lat, dest_long):
        latitude_distance = (dest_lat - self.getLattitude()) * math.pi / 180.0
        longitude_distance = (dest_long - self.getLongitude()) * math.pi / 180.0

        first_latitude = dest_lat * math.pi / 180.0
        second_latitude = self.getLattitude() * math.pi / 180.0

        half_versine = pow(math.sin(latitude_distance / 2), 2) + pow(math.sin(longitude_distance / 2), 2) * math.cos(first_latitude) * math.cos(second_latitude)
        radius = 3959
        angle = 2 * math.asin(math.sqrt(half_versine))
        self.setHeuristic(radius * angle)

    # GETTERS AND SETTERS
    def getState(self):
        return self.__state

    def getCity(self):
        return self.__city

    def getLattitude(self):
        return self.__lat

    def getLongitude(self):
        return self.__long

    def getRoads(self):
        return self.__roads

    def getHeuristic(self):
        return self.__heuristic

    def getG(self):
        return self.__g

    def getF(self):
        return self.__f

    def getParent(self):
        return self.__parent

    def setState(self, state):
        self.__state = state

    def setCity(self, city):
        self.__city = city

    def setLattitude(self, lat):
        self.__lat = lat

    def setLongitude(self, long):
        self.__long = long

    def setRoads(self, roads):
        self.__roads = roads

    def setHeuristic(self, heuristic):
        self.__heuristic = heuristic

    def setG(self, g):
        self.__g = g

    def setF(self, f):
        self.__f = f

    def setParent(self, parent):
        self.__parent = parent

    def __str__(self):
        output = f"""
                    -----------------------------------------------
                    State: {self.getState()} 
                    City: {self.getCity()} 
                    Coordinates (Lat,Long): ({self.getLattitude()},{self.getLongitude()})
                    -----------------------------------------------
                """

        return output
        