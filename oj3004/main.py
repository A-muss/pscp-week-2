"""3d"""
import math
def main():
    """start"""
    planet1 = input().split()
    planet2 = input().split()
    x1 = int(planet1[0])
    y1 = int(planet1[1])
    z1 = int(planet1[2])
    x2 = int(planet2[0])
    y2 = int(planet2[1])
    z2 = int(planet2[2])
    dist = math.sqrt(math.pow(x2-x1,2)+math.pow(y2-y1,2)+math.pow(z2-z1,2))
    print(f"{dist:.2f}")

main()
