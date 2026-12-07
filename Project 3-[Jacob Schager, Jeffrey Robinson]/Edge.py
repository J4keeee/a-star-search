from Node import Node

class Edge:
    """
    Represent roads that connect cities, and use travel time and/or distance to calc a cost for A*.

    """
    __road_name = None
    __src = None
    __dest = None
    __distance = None
    __travel_time = None

    def __init__(self, road_name:str="", src:Node=None, dest:Node=None, distance:float=-1.0, travel_time:float=-1.0) -> None:
        self.setRoadName(road_name)
        self.setSource(src)
        self.setDestination(dest)
        self.setDistance(distance)
        self.setTravelTime(travel_time)

    # HELPERS
    def findOtherEnd(self, node:Node) -> Node:
        """Takes in a node connected to this edge and returns the other node connected.

        Args:
            node: The known node which is the source/destination of this edge.

        Returns:
            The source/destination node which is connected to the other end of this edge.
        """
        if node is self.getSource():
            return self.getDestination()
        if node is self.getDestination():
            return self.getSource()

    # GETTERS AND SETTERS
    def getRoadName(self) -> str | None:
        return self.__road_name

    def getSource(self) -> Node | None:
        return self.__src

    def getDestination(self) -> Node | None:
        return self.__dest

    def getDistance(self) -> float | None:
        return self.__distance

    def getTravelTime(self) -> float | None:
        return self.__travel_time

    def setRoadName(self, road_name: str) -> None:
        self.__road_name = road_name

    def setSource(self, src : Node | None) -> None:
        self.__src = src

    def setDestination(self, dest: Node | None) -> None:
        self.__dest = dest

    def setDistance(self, distance: float) -> None:
        self.__distance = distance

    def setTravelTime(self, travel_time: float) -> None:
        self.__travel_time = travel_time

    def __str__(self) -> str:
        output = f"""
                    --------------------------------
                    Road: {self.getRoadName()}
                    From: {self.getSource().getCity()}
                    To: {self.getDestination().getCity()}
                    Distance: {self.getDistance()} miles
                    -------------------------------- 
                """

        return output