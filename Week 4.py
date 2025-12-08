import py5
import math

for i in range(10):
    print(i)

for i in range (5, 10):
    print(i)

for i in range (10, -1, -1):
    print(i)

s = "I love jaffa cakes"

print(s)
print(f"The value of s is {s}")

love = s[2:6]

print(love)

jaffa = s[7:13]

print(jaffa)

py = s[7:len(s)]

print(py)

py = s[7:18]

print(py)

py = s[-5:len(s)]

print(py)

py = s[len(s) -1: -6: -1]

print(py)

def string_bits(str):
    s = ""
    for i in range(0, len(str), 2):
        print(i)
        s += str [i: i + 1]
    return s

print(string_bits("hello"))

def string_splosion(str):
  s = ""
  for i in range(0, len(str)):
    s += str[0:i + 1]
  return s

print(string_splosion("Code"))

py5.run_sketch()
