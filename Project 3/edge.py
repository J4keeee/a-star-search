from node import Node

class Edge:
    """
    Represent roads that connect cities, and use travel time and/or distance to calc a cost for A*
    - Does an edge know it's parents?
    - Map parents as tuple (x, y)
    - or as __src, __dest
    """
    __road_name = None
    __distance = None
    __travel_time = None
    __parents = None

    def __init__(self, road_name="", distance=-1, travel_time=-1, parents=(Node,Node)):
        self.setRoadName(road_name)
        self.setDistance(distance)
        self.setTravelTime(travel_time)
        self.setParents(parents)

    # GETTERS AND SETTERS
    def getRoadName(self):
        return self.__road_name

    def getDistance(self):
        return self.__distance

    def getTravelTime(self):
        return self.__travel_time

    def getParents(self):
        return self.__parents

    def setRoadName(self, road_name):
        self.__road_name = road_name

    def setDistance(self, distance):
        self.__distance = distance

    def setTravelTime(self, travel_time):
        # This will need to be calculated somehow
        self.__travel_time = travel_time

    def setParents(self, parents):
        self.__parents = parents