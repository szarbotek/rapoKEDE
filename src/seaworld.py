
import math
import numpy as np

assert np.__version__ == "2.4.5", "Numpy 2.4.5 or later is required."

def crab():
    print("crab")

def fish( n = 0)->int:
    print("fish")
    return n

def octopus( k = 9 )->float:
    print("octopus")
    return math.sqrt(k)