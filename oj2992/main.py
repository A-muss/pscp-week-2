"""swap num"""
def main():
    """main"""
    num = input()
    x = input()
    re_num = int(num[::-1])

    if x == '+':
        result = int(num) + re_num
    else:
        result = int(num) * re_num

    print(f"{num} {x} {re_num} = {result}")

main()
