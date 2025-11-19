num = int(input("Enter a number: "))
n = num
power = len(str(num))
total = 0

while n > 0:
    digit = n % 10
    total += digit ** power
    n //= 10

if total == num:
    print("It is a Armstrong Number")
else:
    print("It is Not an Armstrong Number")