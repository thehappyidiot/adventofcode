from enum import Enum

# Fancy shiz
class Waypoint(Enum):
    R = 0
    O = 1
    Y = 2
    G = 3
    B = 4
    V = 5

    def getPosition(waypoint):
        return Waypoint[waypoint.upper()].value

# Wait what did I have to do?

def calculateDistance(start, end):
    if start == end:
        return len(Waypoint)
    
    return (Waypoint.getPosition(end) - Waypoint.getPosition(start)) % len(Waypoint)

def calculateTotalDistance(waypoints):
    totalDistance = 0
    currentPoint = 'r'
    for nextPoint in waypoints:
        totalDistance += calculateDistance(currentPoint, nextPoint)
        currentPoint = nextPoint
    return totalDistance

instructions = ""
with open("day2.txt", "r") as f:
    instructions = f.read()

print(calculateTotalDistance(instructions))

# Part 2:

totalDistance = 0

# Add starting point, position doesn't matter
instructions = instructions + 'r'

# Count the number of each waypoint
waypointCount = {}
for instruction in instructions:
    waypointCount[instruction] = waypointCount.get(instruction, 0) + 1

print("Waypoint Count: ", waypointCount)

# Distance within each type of waypoint (eg. r to r)
for waypoint, count in waypointCount.items():
    totalDistance += (count-1)*6
    print("Distance after ", waypoint, ":", totalDistance)

print("Total Distance within same points:", totalDistance)

# Distance across each type of waypoint (eg. r to b)
currentPoint = 'r'
idealPath = ['v', 'b', 'g', 'y', 'o']
for nextPoint in idealPath:
    if nextPoint in waypointCount:
        totalDistance += calculateDistance(currentPoint, nextPoint)
        currentPoint = nextPoint

print(totalDistance)