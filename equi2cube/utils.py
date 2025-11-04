import math

def clamp(x, min_val, max_val):
    return max(min_val, min(max_val, x))

def mod(x, n):
    return ((x % n) + n) % n
