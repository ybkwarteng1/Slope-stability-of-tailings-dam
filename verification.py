# -*- coding: utf-8 -*-
"""
Created on Fri Dec 25 15:41:49 2026

@author: User
"""

import math
gamma = 20
c = 3
phi = 19.6
xc = 5
yc = 20
H = 10
n = 50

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

lowest = 100
count = 0
for xc in range(0,16):
    for yc in range(12,31):
        exit_x = xc + math.sqrt(xc**2 + yc**2 -(H - yc)**2)
        if exit_x > 20:
            count = count + 1
            F = bishop(xc, yc, 0)
            if F < lowest:
                lowest = F
                best_xc = xc
                best_yc = yc
                
print("Circles tested:", count)
print("Lowest FS=", round(lowest,3))
print("Centre:", best_xc, best_yc)
        