# Christopher A. Lee
# ENBC 322
# Dr. Kyunghun Lee
# Homework 5
# 10/31/2025

### Part 1
#  0  10 5  0  0
#  0  0  2  1  0
#  0  3  0  9  2
#  0  0  0  0  4
#  7  0  0  6  0

### Part 2
# A: {B, 10}, {C, 5}
# B; {C, 2}, {D, 1}
# C: {B, 3}, {D, 9}, {E, 2}
# D: {E, 4}
# E: {A, 7}, {D, 6}

### Part 3
from collections import defaultdict

g = defaultdict(defaultdict)
g['A']['B'] = 10; g['A']['C'] = 5
g['B']['C'] = 2; g['B']['D'] = 1
g['C']['B'] = 3; g['C']['D'] = 9; g['C']['E']= 2
g['D']['E'] = 4
g['E']['A'] = 7; g['E']['D'] = 6
print(g)