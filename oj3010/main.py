"""Quadrant"""
def main():
    """main"""
    x = int(input())
    y = int(input())
    if not x and not y:
        ans = "O"
    elif not y:
        ans = "X"
    elif not x:
        ans = "Y"
    elif x > 0 and y > 0:
        ans = "Q1"
    elif x < 0 < y:
        ans = "Q2"
    elif x < 0 and y < 0:
        ans = "Q3"
    else:
        ans = "Q4"

    print(ans)

main()
