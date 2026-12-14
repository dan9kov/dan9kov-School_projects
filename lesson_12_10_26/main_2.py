import turtle
import time 
import math
t = turtle.Turtle()
t.dot(1)
x, y = 0, 0
t.down()
sm = 0

sm += math.gcd(60, 156)
t.goto(x + 60, y + 156)
x += 60
y += 156
sm += math.gcd(140, 153)
t.goto(x + 140, y - 153)
x += 140
y -= 153
sm += math.gcd(abs(71 - x), abs(80 - y))
t.goto(71, 80)
x = 71
y = 80
sm += math.gcd(111, 7)
t.goto(x - 111, y + 7)
x -= 111
y += 77

sm += math.gcd(60, 156)
t.goto(x + 60, y + 156)
x += 60
y += 156
sm += math.gcd(140, 153)
t.goto(x + 140, y - 153)
x += 140
y -= 153
sm += math.gcd(abs(71 - x), abs(80 - y))
t.goto(71, 80)
x = 71
y = 80


print(sm)
time.sleep(100)
