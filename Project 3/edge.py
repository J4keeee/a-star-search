class Edge:
    __road_name = None
    __distance = None
    __travel_time = None

    def __init__(self, road_name="", distance=-1, travel_time=-1):
        self.setRoadName(road_name)
        self.setDistance(distance)
        self.setTravelTime(travel_time)

    # GETTERS AND SETTERS
    def getRoadName(self):
        return self.__road_name

    def getDistance(self):
        return self.__distance

    def getTravelTime(self):
        return self.__travel_time

    def setRoadName(self, road_name):
        self.__road_name = road_name

    def setDistance(self, distance):
        self.__distance = distance

    def setTravelTime(self, travel_time):
        # Does this need to be calculated ???
        self.__travel_time = travel_time