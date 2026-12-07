from __future__ import annotations
import math
from typing import Self

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from Edge import Edge

class Node:
    """
    Representation of cities and all roads connecting to the city.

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

    def __init__(self, state:str="", city:str="", lat:float=-1.0, long:float=-1.0, roads:list[Edge]=None , heuristic:float=-1.0, g:float = -1.0, f:float = -1.0, parent:Self=None) -> None:
        self.setState(state)
        self.setCity(city)
        self.setLattitude(lat)
        self.setLongitude(long)
        self.setRoads(roads if roads is not None else [])
        self.setHeuristic(heuristic)
        self.setG(g)
        self.setF(f)
        self.setParent(parent)

    # HELPERS
    def addRoad(self, road:Edge) -> None:
        """Adds a road to the list of roads included in the node.

        Args:
            road: An edge object representing a road which connects to this Node/City
        """

        self.getRoads().append(road)


    def getConnectingRoad(self, other_node:Self) -> Edge | None :
        """Takes in a second Node and returns which Edge/Road connects it to this Node.

        Args:
            other_node: The node which is connected to this one.

        Returns:
            The edge connecting this Node to the other if it exists, otherwise returns None.
        """

        for road in self.getRoads():

            if other_node is not None:
                for neighborRoad in other_node.getRoads():
                    if road == neighborRoad:
                        return road
            else:
                return None


    def calculateHeuristic(self, dest_lat:float, dest_long:float) -> None:
        """Uses the haversine formula to determine a heuristic according to the distance from the destination.

        Args:
            dest_lat: The latitude of the destination Node.
            dest_long: The longitude of the destination Node.
        """
        latitude_distance = (dest_lat - self.getLattitude()) * math.pi / 180.0
        longitude_distance = (dest_long - self.getLongitude()) * math.pi / 180.0

        first_latitude = dest_lat * math.pi / 180.0
        second_latitude = self.getLattitude() * math.pi / 180.0

        half_versine = pow(math.sin(latitude_distance / 2), 2) + pow(math.sin(longitude_distance / 2), 2) * math.cos(first_latitude) * math.cos(second_latitude)
        radius = 3959
        angle = 2 * math.asin(math.sqrt(half_versine))
        self.setHeuristic(radius * angle)

    # GETTERS AND SETTERS
    def getState(self) -> str | None:
        return self.__state

    def getCity(self) -> str | None:
        return self.__city

    def getLattitude(self) -> float | None:
        return self.__lat

    def getLongitude(self) -> float | None:
        return self.__long

    def getRoads(self) -> list[Edge] | None:
        return self.__roads

    def getHeuristic(self) -> float | None:
        return self.__heuristic

    def getG(self) -> float | None:
        return self.__g

    def getF(self) -> float | None:
        return self.__f

    def getParent(self) -> Self | None:
        return self.__parent

    def setState(self, state: str) -> None:
        self.__state = state

    def setCity(self, city: str) -> None:
        self.__city = city

    def setLattitude(self, lat: float) -> None:
        self.__lat = lat

    def setLongitude(self, long: float) -> None:
        self.__long = long

    def setRoads(self, roads: list[Edge] | None) -> None:
        self.__roads = roads

    def setHeuristic(self, heuristic: float) -> None:
        self.__heuristic = heuristic

    def setG(self, g: float) -> None:
        self.__g = g

    def setF(self, f: float) -> None:
        self.__f = f

    def setParent(self, parent: Self) -> None:
        self.__parent = parent

    def __str__(self) -> str:
        output = f"""
                    -----------------------------------------------
                    State: {self.getState()} 
                    City: {self.getCity()} 
                    Coordinates (Lat,Long): ({self.getLattitude()},{self.getLongitude()})
                    -----------------------------------------------
                """

        return output
        