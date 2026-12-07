# A* (A Star) search
- North and South Dakota
- At least 10 cities each
- Roads between them
- Find a route with time and distance for given cities
---

## [North Dakota](https://www.northdakota-demographics.com/cities_by_population)

|  #  |    CITY     | POPULATION |       LAT & LONG       |
| :-: | :---------: | :--------: | :--------------------: |
|  1  |    Fargo    |  131,627   | 46.877186, -96.789803  |
|  2  |  Bismarck   |   75,556   | 46.808327, -100.783737 |
|  3  | Grand Forks |   59,042   | 47.925709, -97.036072  |
|  4  |    Minot    |   47,791   | 48.232967, -101.292290 |
|  6  |  Williston  |   28,056   | 48.146545, -103.621814 |
|  7  |  Dickinson  |   25,357   | 46.879882, -102.786483 |
|  9  |  Jamestown  |   15,787   | 46.908435, -98.705482  |
| 10  |  Wahpeton   |   8,010    | 46.286598, -96.605377  |
| 37  |   Bowman    |   1,499    | 46.183061, -103.394906 |
| 215 |   Reeder    |    125     | 46.105839, -102.945442 |
| 230 | Fort Yates  |    107     | 46.086941, -100.630127 |

## [South Dakota](https://www.southdakota-demographics.com/cities_by_population)

|  #  |    CITY     | POPULATION |       LAT & LONG       |
| :-: | :---------: | :--------: | :--------------------: |
|  1  | Sioux Falls |  201,469   | 43.547600, -96.729362  |
|  2  | Rapid City  |   77,946   | 44.084419, -103.233993 |
|  3  |  Aberdeen   |   28,189   | 45.463333, -98.486595  |
|  4  |  Brookings  |   23,984   |  44.311461, -96.79844  |
|  5  |  Watertown  |   23,044   | 44.899211, -97.115289  |
|  6  |  Mitchell   |   15,649   |  43.70953, -98.025379  |
|  7  |   Yankton   |   15,540   | 42.871293, -97.396701  |
|  8  |    Huron    |   14,385   |  44.36308, -98.214388  |
|  9  |   Pierre    |   13,948   | 44.368364, -100.351136 |
| 10  |  Spearfish  |   12,930   | 44.489389, -103.860963 |
| 12  | Vermillion  |   11,878   | 42.780113, -96.932052  |
| 274 |   Midland   |    135     | 44.070533, -101.154579 |

### TODO
- Implementing heuristic function
- Implement a* star alogrithm
    - Adding a populator, to populate h, f, and g with needed values
- Mode to switch f value between distance and travel
- Build the interface

### References
- City Data - [North Dakota](https://www.southdakota-demographics.com/cities_by_population), [South Dakota](https://www.northdakota-demographicscom/cities_by_population)
- Coordinates - [GPS Coordinates](https://www.gps-coordinates.net/)
- Roads and Travel Times - [Google Maps](https://www.google.com/maps)
- Haversine algorithm - [Haversine Formula](https://www.geeksforgeeks.org/dsa/haversine-formula-to-find-distance-between-two-points-on-a-sphere/)
- Fixing Node/Edge circular import conflict - [How to fix](https://realpython.com/python-circular-imports/)