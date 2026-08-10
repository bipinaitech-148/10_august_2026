no = int(input("enter the number = "))
is_prime = True
if no == 1 or no == 0:
    is_prime = False

for i in range(2, no):
    if no % i == 0:
        is_prime = False
        break

if is_prime:
    print(f"{no} is a prime number")
else:
    print(f"{no} is not a prime number")
