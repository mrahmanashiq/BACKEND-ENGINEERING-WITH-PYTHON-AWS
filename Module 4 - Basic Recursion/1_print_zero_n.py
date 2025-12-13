def print_zero_to_n(n: int):
    if n == 0:
        print(n)
        return

    print_zero_to_n(n-1)
    print(n)

if __name__ == "__main__":
    print_zero_to_n(5)