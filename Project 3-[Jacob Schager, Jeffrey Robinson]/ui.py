"""
AI CODE
Agent Name: Claude 
Model Name: Sonnet 5.5
Use: The entire interface/ui was written by AI as per the midterm project guidelines

A* Route Finder - a simple window for the A* search project.

How to use:
    1. Put this file in the same folder as AStar.py, Graph.py, Node.py and Edge.py
       (the data folder with cities.csv and roads.csv should be there too).
    2. Run:  python ui.py
    3. Pick a start city and a destination, choose Time or Distance,
       then click "Find Path".

This file does not change any of the project files. It loads the same CSV files
that AStar.py loads, using the same Node, Edge and Graph classes, and then calls
a_star_search() from AStar.py with the cities you picked.
"""

import csv
import math
import os
import tkinter as tk
import tkinter.font as tkfont
from tkinter import ttk, messagebox

from Node import Node
from Edge import Edge
from Graph import Graph
from AStar import a_star_search


HERE = os.path.dirname(os.path.abspath(__file__))
CITIES_CSV = os.path.join(HERE, "data", "cities.csv")
ROADS_CSV = os.path.join(HERE, "data", "roads.csv")

# Map colors
ROAD_COLOR = "#cbd2db"
ROUTE_COLOR = "#2563eb"
START_COLOR = "#16a34a"
GOAL_COLOR = "#dc2626"
CITY_COLOR = "#ffffff"
CITY_OUTLINE = "#6b7280"
LABEL_COLOR = "#6b7280"
ROUTE_LABEL_COLOR = "#111827"
MAP_BACKGROUND = "#e8edf3"
STATE_FILL = "#ffffff"
STATE_BORDER = "#9aa4b2"
STATE_LABEL_COLOR = "#c5ccd6"

# Simplified outlines of North and South Dakota as (latitude, longitude) points.
# The east and south edges roughly follow the Red, Big Sioux and Missouri rivers.
STATE_OUTLINES = {
    "North Dakota": [
        (49.000, -104.050), (49.000, -97.230), (48.600, -97.160), (48.200, -97.130),
        (47.930, -97.010), (47.450, -96.860), (47.200, -96.810), (46.880, -96.770),
        (46.450, -96.690), (46.280, -96.580), (45.935, -96.560), (45.935, -104.050),
    ],
    "South Dakota": [
        (45.935, -104.050), (45.935, -96.560), (45.300, -96.450), (43.500, -96.450),
        (43.300, -96.580), (43.130, -96.460), (42.830, -96.560), (42.490, -96.480),
        (42.620, -96.680), (42.730, -96.930), (42.830, -97.170), (42.855, -97.400),
        (42.840, -97.750), (42.850, -98.050), (43.000, -98.500), (43.000, -104.050),
    ],
}
# Where each state's name is written (empty spots, away from the cities)
STATE_LABEL_SPOTS = {
    "North Dakota": (48.62, -99.70),
    "South Dakota": (43.42, -101.50),
}


def load_graph():
    """
    Build a new Graph from the CSV files, the same way AStar.main() does.

    a_star_search() saves g, f and parent values on the Node objects, so the UI
    builds a fresh graph before every search. That way one search can't affect
    the next one.
    """
    # Give the Graph its own new dict and list so every load starts empty.
    graph = Graph(cities={}, roads=[])

    with open(CITIES_CSV, "r") as f:
        for city in csv.DictReader(f):
            node = Node(
                state=city.get("state"),
                city=city.get("city"),
                lat=float(city.get("lat")),
                long=float(city.get("long")),
            )
            graph.addCity(node)

    with open(ROADS_CSV, "r") as f:
        for road in csv.DictReader(f):
            src = graph.findCity(road.get("city_1"))
            dest = graph.findCity(road.get("city_2"))
            if src is None or dest is None:
                print(f"Warning: skipping {road.get('road')} "
                      f"({road.get('city_1')!r} - {road.get('city_2')!r}), city not found")
                continue
            edge = Edge(
                road_name=road.get("road"),
                src=src,
                dest=dest,
                distance=float(road.get("miles")),
                travel_time=int(road.get("minutes")),
            )
            graph.addRoad(edge)

    return graph


def format_minutes(minutes):
    """412 -> '412 min (6 h 52 min)'"""
    minutes = round(minutes)
    hours, mins = divmod(minutes, 60)
    if hours:
        return f"{minutes:,} min ({hours} h {mins} min)"
    return f"{minutes} min"


def format_miles(miles):
    return f"{miles:,.1f} mi"


def format_value(value):
    """For the g / h / f table. Infinity means the search never reached that city."""
    if value is None:
        return ""
    if math.isinf(value):
        return "∞"
    return f"{value:,.2f}"


class AStarApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("A* Route Finder")
        self.geometry("980x700")
        self.minsize(780, 540)

        style = ttk.Style(self)
        if style.theme_use() == "default" and "clam" in style.theme_names():
            style.theme_use("clam")

        base = tkfont.nametofont("TkDefaultFont")
        self.font_path = base.copy()
        self.font_path.configure(size=12, weight="bold")
        self.font_small = base.copy()
        self.font_small.configure(size=9)
        self.font_small_bold = base.copy()
        self.font_small_bold.configure(size=9, weight="bold")
        self.font_state = base.copy()
        self.font_state.configure(size=12, weight="bold")

        # Load once so the dropdowns and the map have something to show right away.
        self.graph = load_graph()
        self.route_names = []   # city names on the last path found
        self.route_roads = []   # Edge objects on the last path found

        self.build_controls()
        self.build_summary()
        self.build_status_bar()
        self.build_tabs()

        self.bind("<Return>", lambda event: self.find_path())
        self.clear_results()

    # ------------------------------------------------------------------ layout

    def build_controls(self):
        bar = ttk.Frame(self, padding=(12, 12, 12, 8))
        bar.pack(side="top", fill="x")

        city_names = sorted(self.graph.getCities().keys())

        ttk.Label(bar, text="From:").pack(side="left")
        self.start_var = tk.StringVar()
        start_box = ttk.Combobox(bar, textvariable=self.start_var, values=city_names,
                                 state="readonly", width=18)
        start_box.pack(side="left", padx=(4, 16))

        ttk.Label(bar, text="To:").pack(side="left")
        self.goal_var = tk.StringVar()
        goal_box = ttk.Combobox(bar, textvariable=self.goal_var, values=city_names,
                                state="readonly", width=18)
        goal_box.pack(side="left", padx=(4, 16))

        ttk.Label(bar, text="Shortest by:").pack(side="left")
        self.criteria_var = tk.StringVar(value="time")
        ttk.Radiobutton(bar, text="Time", value="time", variable=self.criteria_var,
                        command=self.clear_results).pack(side="left", padx=(4, 0))
        ttk.Radiobutton(bar, text="Distance", value="distance", variable=self.criteria_var,
                        command=self.clear_results).pack(side="left", padx=(6, 16))

        ttk.Button(bar, text="Find Path", command=self.find_path).pack(side="left")

        # Changing a city clears the old result so the screen always matches the choices.
        start_box.bind("<<ComboboxSelected>>", self.clear_results)
        goal_box.bind("<<ComboboxSelected>>", self.clear_results)

        # Start with the same search AStar.py runs, if those cities are in the data.
        if "Minot" in city_names:
            self.start_var.set("Minot")
        elif city_names:
            self.start_var.set(city_names[0])
        if "Brookings" in city_names:
            self.goal_var.set("Brookings")
        elif len(city_names) > 1:
            self.goal_var.set(city_names[-1])

    def build_summary(self):
        box = ttk.Frame(self, padding=(12, 0, 12, 8))
        box.pack(side="top", fill="x")

        self.path_label = ttk.Label(box, font=self.font_path, justify="left")
        self.path_label.pack(anchor="w")
        self.total_label = ttk.Label(box, justify="left")
        self.total_label.pack(anchor="w", pady=(3, 0))

        # Wrap long paths to the window width.
        box.bind("<Configure>", lambda e: self.path_label.configure(wraplength=e.width - 24))

    def build_status_bar(self):
        cities = len(self.graph.getCities())
        roads = len(self.graph.getRoads())
        ttk.Label(self, text=f"Loaded {cities} cities and {roads} roads from the data folder.",
                  foreground=LABEL_COLOR, padding=(12, 0, 12, 8)).pack(side="bottom", fill="x")

    def build_tabs(self):
        self.tabs = ttk.Notebook(self)
        self.tabs.pack(side="top", fill="both", expand=True, padx=12, pady=(0, 6))

        # Tab 1: map
        map_tab = ttk.Frame(self.tabs)
        self.canvas = tk.Canvas(map_tab, background=MAP_BACKGROUND, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda e: self.draw_map())
        self.tabs.add(map_tab, text="Map")

        # Tab 2: each road on the route
        steps_tab = ttk.Frame(self.tabs, padding=8)
        self.steps_table = self.make_table(steps_tab, [
            ("step", "#", 40, "center"),
            ("from", "From", 160, "w"),
            ("to", "To", 160, "w"),
            ("road", "Road", 140, "w"),
            ("miles", "Miles", 90, "e"),
            ("minutes", "Minutes", 90, "e"),
        ])
        self.tabs.add(steps_tab, text="Route steps")

        # Tab 3: the g, h and f values A* stored on every city
        values_tab = ttk.Frame(self.tabs, padding=8)
        ttk.Label(values_tab, justify="left", foreground=LABEL_COLOR, text=(
            "g = cost from the start city (minutes for Time, miles for Distance)     "
            "h = heuristic: straight-line miles to the destination     f = g + h\n"
            "∞ means the search never reached that city.   Cities on the path are highlighted."
        )).pack(anchor="w", pady=(0, 8))
        self.values_table = self.make_table(values_tab, [
            ("city", "City", 170, "w"),
            ("state", "State", 70, "center"),
            ("g", "g", 110, "e"),
            ("h", "h", 110, "e"),
            ("f", "f", 110, "e"),
        ])
        self.values_table.tag_configure("route", background="#dbeafe")
        self.tabs.add(values_tab, text="A* values (g, h, f)")

    def make_table(self, parent, columns):
        """A Treeview with a scrollbar. columns = [(id, heading, width, anchor), ...]"""
        frame = ttk.Frame(parent)
        frame.pack(fill="both", expand=True)
        table = ttk.Treeview(frame, columns=[c[0] for c in columns], show="headings")
        for col_id, heading, width, anchor in columns:
            table.heading(col_id, text=heading, anchor=anchor)
            table.column(col_id, width=width, anchor=anchor)
        scroll = ttk.Scrollbar(frame, orient="vertical", command=table.yview)
        table.configure(yscrollcommand=scroll.set)
        table.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        return table

    # ------------------------------------------------------------------ actions

    def find_path(self):
        start = self.start_var.get()
        goal = self.goal_var.get()
        criteria = self.criteria_var.get()
        if not start or not goal:
            messagebox.showinfo("A* Route Finder", "Please pick a start city and a destination.")
            return

        # Fresh graph for every search (see load_graph).
        self.graph = load_graph()

        try:
            path = a_star_search(self.graph, start, goal, criteria)
        except IndexError:
            # a_star_search() runs out of cities to check when no roads connect the two cities.
            self.show_no_route(start, goal)
            return
        except Exception as error:
            messagebox.showerror("A* Route Finder", f"The search stopped with an error:\n\n{error}")
            return

        self.show_route(path, criteria)

    def show_route(self, path, criteria):
        # a_star_search() returns the path as Node objects. (If it gets changed
        # back to returning city names, look those up so either way works.)
        nodes = [self.graph.findCity(city) if isinstance(city, str) else city for city in path]
        names = [node.getCity() for node in nodes]

        # Find the road used between each pair of cities on the path.
        steps = []
        for city_a, city_b in zip(nodes, nodes[1:]):
            steps.append((city_a, city_b, self.road_between(city_a, city_b, criteria)))

        self.route_names = names
        self.route_roads = [road for _, _, road in steps if road is not None]

        # Summary at the top
        self.path_label.configure(text="Path:  " + "  →  ".join(names))
        if len(path) == 1:
            self.total_label.configure(text="The start and the destination are the same city.")
        else:
            total_minutes = sum(road.getTravelTime() for road in self.route_roads)
            total_miles = sum(road.getDistance() for road in self.route_roads)
            self.total_label.configure(text=(
                f"Total time: {format_minutes(total_minutes)}        "
                f"Total distance: {format_miles(total_miles)}        "
                f"Roads taken: {len(steps)}"
            ))

        # Route steps table
        self.steps_table.delete(*self.steps_table.get_children())
        for number, (city_a, city_b, road) in enumerate(steps, start=1):
            self.steps_table.insert("", "end", values=(
                number,
                city_a.getCity(),
                city_b.getCity(),
                road.getRoadName() if road else "?",
                f"{road.getDistance():,.1f}" if road else "",
                road.getTravelTime() if road else "",
            ))

        self.fill_values_table()
        self.draw_map()

    def show_no_route(self, start, goal):
        self.route_names = []
        self.route_roads = []
        self.path_label.configure(text=f"No route found from {start} to {goal}.")
        self.total_label.configure(text="There are no roads connecting these two cities.")
        self.steps_table.delete(*self.steps_table.get_children())
        self.fill_values_table()
        self.draw_map()

    def clear_results(self, event=None):
        self.route_names = []
        self.route_roads = []
        self.path_label.configure(text="Pick a start city and a destination, then click Find Path.")
        self.total_label.configure(text="")
        self.steps_table.delete(*self.steps_table.get_children())
        self.values_table.delete(*self.values_table.get_children())
        self.draw_map()

    def road_between(self, city_a, city_b, criteria):
        """The road from city_a to city_b with the lowest cost for the chosen criteria."""
        roads = [road for other, road in self.graph.findNeighbors(city_a) if other is city_b]
        if not roads:
            return None
        if criteria == "distance":
            return min(roads, key=lambda road: road.getDistance())
        return min(roads, key=lambda road: road.getTravelTime())

    def fill_values_table(self):
        table = self.values_table
        table.delete(*table.get_children())
        cities = sorted(self.graph.getCities().values(), key=lambda city: city.getCity())
        for city in cities:
            tags = ("route",) if city.getCity() in self.route_names else ()
            table.insert("", "end", tags=tags, values=(
                city.getCity(),
                city.getState(),
                format_value(city.getG()),
                format_value(city.getHeuristic()),
                format_value(city.getF()),
            ))

    # ------------------------------------------------------------------ map

    def draw_map(self):
        canvas = self.canvas
        canvas.delete("all")
        cities = list(self.graph.getCities().values())
        width, height = canvas.winfo_width(), canvas.winfo_height()
        if not cities or width < 100 or height < 100:
            return

        # Size the map so both states and every city fit.
        all_points = [(city.getLattitude(), city.getLongitude()) for city in cities]
        for outline in STATE_OUTLINES.values():
            all_points += outline
        lats = [lat for lat, _ in all_points]
        longs = [long for _, long in all_points]

        # Turn latitude / longitude into x / y pixels. Longitude is squeezed by
        # cos(latitude) so the map isn't stretched sideways.
        squeeze = math.cos(math.radians((min(lats) + max(lats)) / 2))
        min_x, max_x = min(longs) * squeeze, max(longs) * squeeze
        min_y, max_y = min(lats), max(lats)
        span_x = max(max_x - min_x, 1e-9)
        span_y = max(max_y - min_y, 1e-9)

        pad_x, pad_y = 80, 40
        scale = min((width - 2 * pad_x) / span_x, (height - 2 * pad_y) / span_y)
        left = (width - span_x * scale) / 2
        top = (height - span_y * scale) / 2

        def to_xy(lat, long):
            return left + (long * squeeze - min_x) * scale, top + (max_y - lat) * scale

        def point(city):
            return to_xy(city.getLattitude(), city.getLongitude())

        # The two states go first so everything else is drawn on top of them.
        for outline in STATE_OUTLINES.values():
            coords = [number for lat, long in outline for number in to_xy(lat, long)]
            canvas.create_polygon(coords, fill=STATE_FILL, outline=STATE_BORDER, width=1.5)
        state_name_boxes = []
        for name, (lat, long) in STATE_LABEL_SPOTS.items():
            x, y = to_xy(lat, long)
            text_id = canvas.create_text(x, y, text=" ".join(name.upper()),
                                         font=self.font_state, fill=STATE_LABEL_COLOR)
            state_name_boxes.append(canvas.bbox(text_id))

        # Every road in light gray
        for road in self.graph.getRoads():
            x1, y1 = point(road.getSource())
            x2, y2 = point(road.getDestination())
            canvas.create_line(x1, y1, x2, y2, fill=ROAD_COLOR, width=2)

        # The route in thick blue
        for road in self.route_roads:
            x1, y1 = point(road.getSource())
            x2, y2 = point(road.getDestination())
            canvas.create_line(x1, y1, x2, y2, fill=ROUTE_COLOR, width=5, capstyle="round")

        # Cities: green = start, red = destination, blue = on the route.
        start = self.graph.findCity(self.start_var.get())
        goal = self.graph.findCity(self.goal_var.get())

        def is_important(city):
            return city is start or city is goal or city.getCity() in self.route_names

        # Route cities are drawn last so they sit on top.
        cities.sort(key=is_important)
        dots = {city.getCity(): point(city) for city in cities}

        # Pick a spot for each name so names don't land on top of each other.
        # Route cities get first pick.
        label_spots = {}
        taken = list(state_name_boxes)  # city names also stay off the state names
        for city in reversed(cities):
            label_spots[city.getCity()] = self.place_label(
                city.getCity(), dots, taken, width, height, is_important(city))

        for city in cities:
            x, y = point(city)
            on_route = city.getCity() in self.route_names
            if city is start:
                color, radius = START_COLOR, 7
            elif city is goal:
                color, radius = GOAL_COLOR, 7
            elif on_route:
                color, radius = ROUTE_COLOR, 5
            else:
                color, radius = CITY_COLOR, 4
            outline = CITY_OUTLINE if color == CITY_COLOR else color
            canvas.create_oval(x - radius, y - radius, x + radius, y + radius,
                               fill=color, outline=outline, width=1.5)

            important = is_important(city)
            font = self.font_small_bold if important else self.font_small
            text_color = ROUTE_LABEL_COLOR if important else LABEL_COLOR
            anchor, text_x, text_y = label_spots[city.getCity()]
            canvas.create_text(text_x, text_y, text=city.getCity(), anchor=anchor,
                               font=font, fill=text_color)

        self.draw_legend()

    def place_label(self, name, dots, taken, width, height, important):
        """
        Choose where a city's name goes: right of the dot if there's room,
        otherwise left, above or below. Returns (anchor, x, y) for create_text.
        """
        x, y = dots[name]
        font = self.font_small_bold if important else self.font_small
        w = font.measure(name)
        h = font.metrics("linespace")
        side_gap, top_gap = 11, 8

        options = [
            ("w", x + side_gap, y, (x + side_gap, y - h / 2, x + side_gap + w, y + h / 2)),  # right
            ("e", x - side_gap, y, (x - side_gap - w, y - h / 2, x - side_gap, y + h / 2)),  # left
            ("s", x, y - top_gap, (x - w / 2, y - top_gap - h, x + w / 2, y - top_gap)),    # above
            ("n", x, y + top_gap, (x - w / 2, y + top_gap, x + w / 2, y + top_gap + h)),    # below
        ]

        def fits(box):
            left, top, right, bottom = box
            if left < 2 or right > width - 2 or top < 30 or bottom > height - 2:  # 30 = below the legend
                return False
            for other in taken:  # another name already there?
                if left < other[2] and right > other[0] and top < other[3] and bottom > other[1]:
                    return False
            for other_name, (dot_x, dot_y) in dots.items():  # another city's dot there?
                if other_name != name and left < dot_x + 7 and right > dot_x - 7 \
                        and top < dot_y + 7 and bottom > dot_y - 7:
                    return False
            return True

        for anchor, text_x, text_y, box in options:
            if fits(box):
                taken.append(box)
                return anchor, text_x, text_y

        # No spot is completely clear: use the right side (or the left near the right edge).
        anchor, text_x, text_y, box = options[0] if options[0][3][2] <= width - 2 else options[1]
        taken.append(box)
        return anchor, text_x, text_y

    def draw_legend(self):
        canvas = self.canvas
        x, y = 14, 16
        canvas.create_oval(x - 6, y - 6, x + 6, y + 6, fill=START_COLOR, outline=START_COLOR)
        canvas.create_text(x + 12, y, text="Start", anchor="w", font=self.font_small)
        x += 70
        canvas.create_oval(x - 6, y - 6, x + 6, y + 6, fill=GOAL_COLOR, outline=GOAL_COLOR)
        canvas.create_text(x + 12, y, text="Destination", anchor="w", font=self.font_small)
        x += 105
        canvas.create_line(x - 8, y, x + 14, y, fill=ROUTE_COLOR, width=5, capstyle="round")
        canvas.create_text(x + 22, y, text="Route", anchor="w", font=self.font_small)
        x += 75
        canvas.create_line(x - 8, y, x + 14, y, fill=ROAD_COLOR, width=2)
        canvas.create_text(x + 22, y, text="Other roads", anchor="w", font=self.font_small)


def main():
    for path in (CITIES_CSV, ROADS_CSV):
        if not os.path.exists(path):
            root = tk.Tk()
            root.withdraw()
            messagebox.showerror("A* Route Finder", (
                f"Couldn't find:\n{path}\n\n"
                "Make sure ui.py is in the same folder as AStar.py and the data folder."
            ))
            root.destroy()
            return

    app = AStarApp()
    app.mainloop()


if __name__ == "__main__":
    main()

"""
End AI CODE
"""