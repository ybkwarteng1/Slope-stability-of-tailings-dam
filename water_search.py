# -*- coding: utf-8 -*-
"""
Created on Fri Dec 25 15:41:49 2026

@author: User
"""

import math
gamma = 18
c = 10
phi = 30
xc = 5
yc = 20
H = 10
n = 10

def bishop(xc, yc, water_ratio):
    R = math.sqrt(xc**2 + yc**2)
    b = (xc + math.sqrt(R**2-(H - yc)**2))/n
    tan_phi = math.tan(math.radians(phi))
    F = 1.5
    for step in range(1,31):
        top = 0
        bottom = 0
        for i in range(1, n+1):
            x = (i - 0.5) * b
            ground = min(x/2, H)
            circle = yc - math.sqrt(R**2 - (x - xc)**2)
            W = gamma * (ground - circle) * b
            alpha = math.asin((x-xc)/R)
            water = water_ratio * ground
            u = 9.81 * max(water - circle,0)
            m = math.cos(alpha) + math.sin(alpha) * math.tan(math.radians(phi))/F
            top = top + (c * b + (W - u * b) * tan_phi)/m
            bottom = bottom + W * math.sin(alpha)
        F = top/bottom
    return F


def search(water_ratio):
    lowest = 100
    for xc in range(0,16): 
        for yc in range (12,31):
            exit_x = xc + math.sqrt(xc**2 + yc**2 - (H - yc)**2)
            if exit_x > 20:
                F = bishop(xc, yc, water_ratio)
                if F < lowest:
                    lowest = F
    return lowest

ratios = []
results = []
for k in range(0,11):
    water_ratio = k/10
    F = search(water_ratio)
    ratios.append(water_ratio)
    results.append(F)
    print(water_ratio, round(F,3))
    
import matplotlib.pyplot as plt
plt.plot(ratios, results, color="blue", label="lowest Bishop FS")
plt.axhline(1.5,color = "orange", linestyle = "--", label = "Target, 1.5")
plt.axhline(1.0,color = "red", linestyle = "--", label = "Failure, 1.0")
plt.xlabel("Water level (fraction of slope height)")
plt.ylabel("Lowest factor of safety")
plt.legend()
plt.savefig("water_search.png", dpi = 300)
plt.show()

print(round(search(0.62), 3))
