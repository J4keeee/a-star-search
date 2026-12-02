from node import Node

class Edge:
    """
    Represent roads that connect cities, and use travel time and/or distance to calc a cost for A*
    - Does an edge know it's parents?
    - Map parents as tuple (x, y)
    - or as __src, __dest
    """
    __road_name = None
    __src = None
    __dest = None
    __distance = None
    __travel_time = None

    def __init__(self, road_name, src, dest, distance, travel_time=None):
        self.setRoadName(road_name)
        self.setSource(src)
        self.setDestination(dest)
        self.setDistance(distance)
        self.setTravelTime(travel_time)

    # HELPERS
    def findOtherEnd(self, node):
        if node is self.getSource():
            return self.getDestination()
        if node is self.getDestination():
            return self.getSource()

    # GETTERS AND SETTERS
    def getRoadName(self):
        return self.__road_name

    def getSource(self):
        return self.__src

    def getDestination(self):
        return self.__dest

    def getDistance(self):
        return self.__distance

    def getTravelTime(self):
        return self.__travel_time

    def setRoadName(self, road_name):
        self.__road_name = road_name

    def setSource(self, src):
        self.__src = src

    def setDestination(self, dest):
        self.__dest = dest

    def setDistance(self, distance):
        self.__distance = distance

    # Potential to convert this to something like # Hours, # Minutes
    # Currently based on the csv datam travel time is based in minutes
    def setTravelTime(self, travel_time):
        self.__travel_time = travel_time

    def __str__(self):
        output = f"""
                    --------------------------------
                    Road: {self.getRoadName()}
                    From: {self.getSource().getCity()}
                    To: {self.getDestination().getCity()}
                    Distance: {self.getDistance()} miles
                    -------------------------------- 
                """

        return output