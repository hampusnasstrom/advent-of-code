from collections import Counter

with open('input.txt') as f:
    program = f.read().strip()

# PART 1
waypoints = 'roygbv'
distances = {}
for i, start in enumerate(waypoints):
    for j, stop in enumerate(waypoints):
        distances[start + stop] = abs(1 + (j - i + 5) % 6)

distance = 0
position = 'r'
for destination in program:
    distance += distances[position + destination]
    position = destination
print(distance)

# PART 2
waypoints = 'roygbvroygbv'
counter = Counter(program)
distance = 0
position = 'r'
while +counter.total():
    idx = waypoints.find(position)
    for option in waypoints[idx+6::-1]:
        if option in +counter:
            distance += distances[position + option]
            position = option
            counter.subtract(option)
            break
print(distance)
