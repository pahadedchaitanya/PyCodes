# bomb = ['BANG','BOOM','BAM','POW','POOF']
# print(*bomb)
# print(*bomb)
# print(*bomb)
#
#
# a = "raaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
# while not a.isprintable():
#     print(a.upper())
# else:
#     print(a)

# import turtle
# t = turtle.Turtle()
# i = 0
# t.left(85)
# t.pensize(10)
# t.color("red")
# t.speed("fastest")
# while i < 45:
#     i = 45
#     t.forward(100)
#     t.left(70)
#     t.forward(100)
#
#
#  import string as ammo
# gun = list(ammo.ascii_uppercase)
# for i in range (11):
#     print(gun.pop())
#
#
#
# turtle.done()
# turtle.bye()

# import matplotlib.pyplot as plt
# import numpy as np
# while True:
#     val = np.random.randint(1,10,10)
#     plt.bar(range(len(val)),val)
#     plt.show()

# val = np.random.randint(1,10,20)
# plt. figure(figsize=(10, 5))
# plt. errorbar (range(len(val)), val, val,
# fmt='o', capsize=6)
# plt. show()



import pygame
pygame. init ()
screen = pygame. display. set_mode((4000, 2000) )
clock = pygame . time . Clock ()
square_pos = pygame. Rect (2950, 1920, 50, 50)
while True:
    if pygame . event. get (pygame. QUIT): break
    screen. fill("black")
    pygame. draw. rect(screen, "red", square_pos)
    pygame . display. flip()
    clock. tick(60)
pygame. quit ()