import py5

players = ["Bryan", "Mary", "Peter", "Mari", "Michael"]
health = [100, 250, 300, 500, 20]

print(len(players))

print(players[0] + " is at the top of the list!")
print(f"{players[0]} is at the top of the list!")
print(f"{players[0]}'s health is at {health[0]}")

players.append("Senan")
health.append(134)

for i in range(len(players)):
    print(f"{players[i]}'s health is at {health[i]}")

lowest_health = min(health)

lowest_index = 0
for i in range(len(health)):
    if health[i] < health[lowest_index]:
        lowest_index = i

print(f"{players[lowest_index]} has the lowest health")

highest_health = max(health)

highest_index = 0
for j in range(len(health)):
    if health[j] > health[highest_index]:
        highest_index = j

print(f"{players[highest_index]} has the highest health")

for i in range(len(players) -1, -1, -1):
    print(f"{players[i]} {health[i]}")

s = "I love python"

love = s[2:6]
print(love)

love = s[6:2:-1]
print(love)

bryan =  {"name" : "Bryan", "health" : 100, "armor": 60}

print(bryan["name"])
print(bryan["health"])
print(bryan["armor"])

all_players = [{"name" : "Pat", "health" : 60, "armor": 80}]
all_players.append(bryan)

for i in range(len(all_players)):
    print(f"{all_players[i]["name"]}")
    print(f"{all_players[i]["health"]}")
    print(f"{all_players[i]["armor"]}")

s = "Donkey Kong"

names = s.split(" ")

for i in range(len(names)):
    print(names[i])

for n in names:
    print(n)

if s.startswith("Donkey"):
    print("Ooooo banana")

s_lower = s.lower()
print(s_lower)

power_ups = [{"x": 100, "y": 200},
             {"x": 200, "y": 150},
              {"x": 50, "y": 20},
             {"x": 150, "y": 90}]

def setup():
    py5.size(500, 500)

def draw():
    global power_ups
    for i in range(len(power_ups)):
        power = power_ups[i]
        py5.circle(power["x"], power ["y"], 50)

py5.run_sketch()