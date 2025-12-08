# TASK 1 - PLAYER NAMES AND WELCOME MESSAGES

s = "xX_DARKESTDESTROYER_Xx"

s_lower = s.lower()
print(s_lower)

username = s_lower[3:19]
print(username)

print(f"Welcome, {username}!")

# TASK 2 - DIALOGUE SYSTEM

dialogue = "Greetings, traveler! I have a quest for you. Find the ancient sword in the dark forest."

first_sentence = dialogue[0:20]
print(first_sentence)

last_20 = dialogue[-20:]
print(last_20)

print(dialogue[::2])

word_to_find = "quest"
start_index = dialogue.find(word_to_find)
if start_index != -1:
    extracted_word = dialogue[start_index:start_index + len(word_to_find)]
    print(word_to_find)

# TASK 3 - CHEAT CODE PARSER

cheat_code = "POWERUP_HEALTH_MAX"
print(cheat_code)

parts = cheat_code.split("_")
for i in range(len(parts)):
    print(parts[i])

spacey = cheat_code.replace("_", " ")
print(spacey)

print(cheat_code[0:7])
print(cheat_code[8:14])
print(cheat_code[15:18])