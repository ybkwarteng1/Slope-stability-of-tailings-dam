# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import math
gamma = 18
c = 10
phi = 30
xc = 5
yc = 20
H = 10
n = 10


R = math.sqrt(xc**2 + yc**2)
b = (xc + math.sqrt(R**2-(H - yc)**2))/n

total_driving = 0
total_resisting = 0

for i in range(1, n+1):
    x = (i - 0.5) * b
    ground = min(x/2, H)
    circle = yc - math.sqrt(R**2 - (x - xc)**2)
    height = ground - circle
    alpha = math.asin((x-xc)/R)
    W = gamma * height * b
    driving = W * math.sin(alpha)
    cohesion_part = c * b/math.cos(alpha)
    friction_part = W * math.cos(alpha)*math.tan(math.radians(phi))
    resisting = cohesion_part + friction_part
    print(i, round(W,1), round(driving,1), round(resisting,1))

    total_driving = total_driving + driving
    total_resisting = total_resisting + resisting

FS = total_resisting/total_driving
print("Factor of safety =", round(FS,3))
F = FS
water_ratio = 0.6356
for step in range(1,11):
    top = 0
    for i in range(1, n+1):
        x = (i - 0.5) * b
        ground = min(x/2, H)
        circle = yc - math.sqrt(R**2 - (x - xc)**2)
        W = gamma * (ground - circle) * b
        alpha = math.asin((x-xc)/R)
        water = water_ratio * ground
        u = 9.81 * max(water - circle,0)
        m = math.cos(alpha) + math.sin(alpha) * math.tan(math.radians(phi))/F
        top = top + (c * b + (W - u * b) * math.tan(math.radians(phi)))/m
    F = top/ total_driving
    print("Step", step, "FS =", round(F,4))
        
print("Bishop factor of safety =", round(F,3))

import matplotlib.pyplot as plt

ground_x = [-5,0,20,30]
ground_y = [0,0,10,10]
plt.plot(ground_x, ground_y, color = "brown", label = "Ground")

arc_x = []
arc_y = []
for i in range(0,101):
    x = i * (n * b)/100
    y = yc - math.sqrt(R**2 - (x - xc)**2)
    arc_x.append(x)
    arc_y.append(y)    
plt.plot(arc_x, arc_y, color = "red", label = "Slip circle")

plt.axis("equal")
plt.xlabel("Distance (m)")
plt.ylabel("Height (m)")
plt.title("Factor of safety = " + str(round(FS,3)))
plt.legend()
plt.savefig("slip_circle.png", dpi = 300)
plt.show()

ratios = []
results = []
for k in range(0,21):
    water_ratio = k / 20
    F = FS
    for step in range(1,11):
        top = 0
        for i in range(1, n+1):
            x = (i - 0.5) * b
            ground = min(x/2, H)
            circle = yc - math.sqrt(R**2 - (x - xc)**2)
            W = gamma * (ground - circle) * b
            alpha = math.asin((x-xc)/R)
            water = water_ratio * ground
            u = 9.81 * max(water - circle,0)
            m = math.cos(alpha) + math.sin(alpha) * math.tan(math.radians(phi))/F
            top = top + (c * b + (W - u * b) * math.tan(math.radians(phi)))/m
        F = top/ total_driving
    ratios.append(water_ratio)
    results.append(F)
    print(water_ratio, round(F,3))

plt.figure()
plt.plot(ratios,results, color = "blue", label = "Bishop FS")
plt.axhline(1.5, color= "orange", linestyle="--", label="Target,1.5")
plt.axhline(1.0, color = "red", linestyle="--", label="Failure, 1.0")
plt.xlabel("Water level(fraction of slope height)")
plt.ylabel("Factor of safety")
plt.legend()
plt.savefig("water_effect.png", dpi = 300)
plt.show()
