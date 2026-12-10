from turtle import *
screensize(10000,10000)
m = 10
lt(90)
tracer(0)
for i in range(8):
    fd(16*m)
    rt(90)
    fd(22*m)
    rt(90)
up()
fd(5*m)
rt(90)
fd(5*m)
lt(90)
down()
for i in range(8):
    fd(52*m)
    rt(90)
    fd(77*m)
    rt(90)
for x in range(5,23):
    for y in range(5,17):
        teleport(x*m,y*m)
        dot(3,"pink")
print((23-6) * (17-6))
update()
done()