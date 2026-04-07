# 5(i) Find the sum of all the primes below two million.
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

total = 0

for num in range(2, 2000000):
    if is_prime(num):
        total += num

print("sum of all the primes below two million = ",total)