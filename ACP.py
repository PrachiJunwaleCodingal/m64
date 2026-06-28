def power_of_two(n):
    if n == 0:
        return 1
    return 2 * power_of_two(n - 1)


n=int(input("Enter any number:"))
print(power_of_two(n))  
