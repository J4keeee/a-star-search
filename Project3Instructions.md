# Project 3: Informed Search

**Course:** CYBR 441

**Instructor:** Nathan Roth

---

This project serves as an implementation of the A* algorithm.  

### Submission Instructions

Create a folder named:

Project3-[Your Name]

Within this folder, you do not need to create subfolders, as there is a single problem.

Place all files related to a given problem in its corresponding folder.

When complete, submit the Github link as your submissions. Ensure that the project is shared with me so I can view it. If I am unable to view it, you will not receive credit or a credit penalty.

You also need to replicate this file structure locally and submit a zip file of this directory.  You can choose to only do this option as well.

---

### Style and Documentation Requirements

For this and future projects, be sure to include good style and documentation. Follow the guildelines of the style guide.  If there are any conflicts between this assignment and the style guide, prioritize the requirments of the assignment page.

### AI Usage
You may use AI tools for the interface, and only in designing the interface.

## Grading Rubric

There are no automated testing modules for this.  I will run each of your programs individually.  Because of the nature of grading a large number of programs in an appropriate time, I will not spend time debugging your program if it does not work.

### Problem 1 (54 points total)

- Each city is represented appropriately: 4 points
- Each road is represented appropriately: 4 points
- The road network has enough detail and is correct: 4 points
- A* finds the optimal path between two cities: 14 points
- The correct path and its cost is displayed: 12 points
- Extension: 6 points
- Style, documentation, comments, and miscellaneous: 10 points

### Problem 2: 6 points total

- Reflection questions answered and scored: 6 points

---

## Problem 1

This is a group project.  You will pick a group of `n` neighboring US states (where `n=group size`), and I will ensure that you pick different ones from other people in class.  You will populate your world with different cities from each state along with their roadway connections, and allow the user to navigate from any city in your world to any other city.  You should use A* to find the shortest real-world path between any two cities, output the path and the time that it will take.

### Step 1: Create the World
You and your group will pick your neighboring states.  For completeness, you need at least 10 cities in each state.  I recommend each person in your group creating the data for a different state.  For heuristic purposes, I recommend storing the latitude and longitude of each city, which should easily be found on Wikipedia or another website.

You need to also store the roads connecting each city.  Each road needs to know which two cities it is connecting as well as its name.  So for example, if you were navigating from Grand Island to Ogallala, you would need to be able to see that part of your trip  takes I-80 from Kearney to NP.

You can store this in a file that you read into your program, or by hardwiring these into your code as well.  You will not receive a penalty or bonus either way.

Remember, your goal will be to find the shortest time traveling between any two cities.  You might need more information than I am specifically mentioning here.  You will need to reference Google maps when populating your world.

### Step 2: Implement A*
Use your knowledge of A* to create the algorithm.  It needs to take in a starting and ending city and calculate the best route, both in terms of which cities you hit along the way, and the overall time.  Note that you need to be able to perform interstate navigation, so the start and end may be in different states.  For your heuristics, I would use the [haversine formula](https://en.wikipedia.org/wiki/Haversine_formula) for distance

### Step 3: Create an Interface
Using TKinter or another Python GUI (even a web app is fine), create a user interface where the user has the ability to pick the start, destination, run the algorithm, and view the results.  Note that you do NOT need to show a map here, you can simply list the stops along the way and the cost and that is ok.  


### Step 4: Document
Create a readme file that explains how to run your application.  Indicate how each member of your group contributed.

### Step 5: Extend
As an optional extension, allow the the user to pick whether they want to go based off of lowest time or shortest distance.


---

## Problem 2

Problem 2 will be answered in a post-submission reflection form.