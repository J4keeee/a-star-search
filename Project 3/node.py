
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

    def __init__(self, state="", city="", lat=-1.0, long=-1.0, roads=None):
        self.setState(state)
        self.setCity(city)
        self.setLattitude(lat)
        self.setLongitude(long)
        self.setRoads(roads if roads is not None else [])

    # HELPERS
    def addRoad(self, road):
        self.getRoads().append(road)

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

    def __str__(self):
        output = f"""
                    -----------------------------------------------
                    State: {self.getState()} 
                    City: {self.getCity()} 
                    Coordinates (Lat,Long): ({self.getLattitude()},{self.getLongitude()})
                    -----------------------------------------------
                """

        return output
        