"""rabbit"""
def main():
    """start"""
    list_vegetable = input().split()
    carrot = int(list_vegetable[0])
    cabagge = int(list_vegetable[1])
    tomato = int(list_vegetable[2])
    price = (carrot*10)+(cabagge*25)+(tomato*3)
    print(price)
main()
