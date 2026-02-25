upper = int(input("Enter the highest number in the range you want to sort out:"))
lower = int(input("Enter the lowest number in the range you want to sort out:"))

print("The prime numbers between",lower, "and", upper, "are:")

for num in range(lower, upper + 1):
    if num > 1:
        for i in range (2, num):
            if (num % i) == 0:
                break
        else:
            print(num)
