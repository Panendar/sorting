import math
def distance(x1,y1,x2,y2):
    dis = math.sqrt(math.pow(x1-x2,2)+math.pow(y1-y2,2))
    return dis
print(f"{distance(3, 4, 4, 3):.6f}")