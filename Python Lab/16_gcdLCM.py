# 9(ii) Write function to compute gcd, lcm of two numbers. Each function shouldn’t exceed one line.
def gcd(a, b): return b and gcd(b, a % b) or a

def lcm(a, b): return a * b // gcd(a, b)

print("GCD: ",gcd(12, 18))   # 6
print("LCM: ",lcm(12, 18))   # 36