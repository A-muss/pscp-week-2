"""RABBIT"""
def main():
    """start"""
    info = input().split()
    price = int(input())
    width = int(info[0])
    length = int(info[1])
    layer = int(info[2])
    a = ((width*2)+(length*2))*layer
    print(a)
    print(a*price)
main()
