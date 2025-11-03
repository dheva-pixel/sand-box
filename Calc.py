def add(x,y):
    return x + y
def subtract(x,y):
    return x - y
def multiply(x,y):
    return x * y
def divide(x,y):
    if y == 0:
        return "Error! Division by zero."
    return x / y
def power(x,y):
    return x ** y
def modulus(x,y):
    return x % y
def floor_divide(x,y):
    if y == 0:
        return "Error! Division by zero."  
    return x // y
def square_root(x):
    if x < 0:
        return "Error! Cannot compute square root of a negative number."
    return x ** 0.5
def cube_root(x):
    if x < 0:
        return -(-x) ** (1/3)
    return x ** (1/3)
def factorial(x):
    if x < 0:
        return "Error! Factorial of a negative number doesn't exist."
    if x == 0 or x == 1:
        return 1
    result = 1
    for i in range(2, x + 1):
        result *= i
    return result
def percentage(x, y):
    return (x / y) * 100
def logarithm(x, base=10):
    import math
    if x <= 0:
        return "Error! Logarithm of non-positive numbers is undefined."
    if base <= 1:
        return "Error! Logarithm base must be greater than 1."
    return math.log(x, base)
def sine(x):
    import math
    return math.sin(math.radians(x))
def cosine(x):
    import math
    return math.cos(math.radians(x))
def tangent(x):
    import math
    return math.tan(math.radians(x))
def cotangent(x):
    import math
    if x % 180 == 0:
        return "Error! Cotangent is undefined for this angle."
    return 1 / math.tan(math.radians(x))
def secant(x):
    import math
    if x % 90 == 0 and (x // 90) % 2 != 0:
        return "Error! Secant is undefined for this angle."
    return 1 / math.cos(math.radians(x))
def cosecant(x):
    import math
    if x % 180 == 0:
        return "Error! Cosecant is undefined for this angle."
    return 1 / math.sin(math.radians(x))
def radians_to_degrees(x):
    import math
    return math.degrees(x)
def degrees_to_radians(x):
    import math
    return math.radians(x)
def mean(numbers):
    if len(numbers) == 0:
        return "Error! Cannot compute mean of an empty list."
    return sum(numbers) / len(numbers)
def median(numbers):
    if len(numbers) == 0:
        return "Error! Cannot compute median of an empty list."
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_numbers[mid - 1] + sorted_numbers[mid]) / 2
    else:
        return sorted_numbers[mid]
def mode(numbers):
    from collections import Counter
    if len(numbers) == 0:
        return "Error! Cannot compute mode of an empty list."
    count = Counter(numbers)
    max_count = max(count.values())
    modes = [k for k, v in count.items() if v == max_count]
    if len(modes) == len(count):
        return "Error! No mode found."
    return modes[0]
def variance(numbers):
    if len(numbers) == 0:
        return "Error! Cannot compute variance of an empty list."
    mean_value = mean(numbers)
    return sum((x - mean_value) ** 2 for x in numbers) / len(numbers)
def standard_deviation(numbers):
    import math
    if len(numbers) == 0:
        return "Error! Cannot compute standard deviation of an empty list."
    return math.sqrt(variance(numbers))
def permutation(n, r):
    if r > n or n < 0 or r < 0:
        return "Error! Invalid values for n and r."
    return factorial(n) // factorial(n - r)
def combination(n, r):
    if r > n or n < 0 or r < 0:
        return "Error! Invalid values for n and r."
    return factorial(n) // (factorial(r) * factorial(n - r))
def gcd(x, y):
    while y:
        x, y = y, x % y
    return x
def lcm(x, y):
    if x == 0 or y == 0:
        return "Error! LCM of zero is undefined."
    return abs(x * y) // gcd(x, y)
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
def prime_factors(n):
    factors = []
    if n <= 1:
        return factors
    for i in range(2, int(n**0.5) + 1):
        while n % i == 0:
            factors.append(i)
            n //= i
    if n > 1:
        factors.append(n)
    return factors
def fibonacci(n):
    if n <= 0:
        return "Error! Fibonacci sequence is not defined for non-positive integers."
    sequence = [0, 1]
    for i in range(2, n):
        sequence.append(sequence[-1] + sequence[-2])
    return sequence[:n]
def collatz_sequence(n):
    if n <= 0:
        return "Error! Collatz sequence is not defined for non-positive integers."
    sequence = [n]
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        sequence.append(n)
    return sequence
def quadratic_roots(a, b, c):
    import cmath
    if a == 0:
        return "Error! Coefficient 'a' cannot be zero in a quadratic equation."
    d = b**2 - 4*a*c
    root1 = (-b + cmath.sqrt(d)) / (2*a)
    root2 = (-b - cmath.sqrt(d)) / (2*a)
    return (root1, root2)
def arithmetic_sequence(a, d, n):
    return [a + i * d for i in range(n)]
def geometric_sequence(a, r, n):
    return [a * r**i for i in range(n)]
def sum_of_arithmetic_sequence(a, d, n):
    return n / 2 * (2 * a + (n - 1) * d)
def sum_of_geometric_sequence(a, r, n):
    if r == 1:
        return a * n
    return a * (1 - r**n) / (1 - r)
def harmonic_mean(numbers):
    if len(numbers) == 0 or any(x == 0 for x in numbers):
        return "Error! Cannot compute harmonic mean of an empty list or list with zero."
    return len(numbers) / sum(1 / x for x in numbers)
def weighted_mean(values, weights):
    if len(values) == 0 or len(values) != len(weights):
        return "Error! Values and weights must be of the same non-zero length."
    return sum(v * w for v, w in zip(values, weights)) / sum(weights)
def geometric_mean(numbers):
    import math
    if len(numbers) == 0 or any(x < 0 for x in numbers):
        return "Error! Cannot compute geometric mean of an empty list or list with negative numbers."
    product = 1
    for num in numbers:
        product *= num
    return product ** (1 / len(numbers))
def quadratic_sum(n):
    if n < 1:
        return "Error! n must be a positive integer."
    return n * (n + 1) * (2 * n + 1) // 6
def triangular_number(n):
    if n < 1:
        return "Error! n must be a positive integer."
    return n * (n + 1) // 2
def pascal_triangle(n):
    if n < 1:
        return "Error! n must be a positive integer."
    triangle = []
    for i in range(n):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
        triangle.append(row)
    return triangle 
def collatz_steps(n):
    if n <= 0:
        return "Error! Collatz sequence is not defined for non-positive integers."
    steps = 0
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        steps += 1
    return steps
def digit_sum(n):
    if n < 0:
        return "Error! n must be a non-negative integer."
    return sum(int(digit) for digit in str(n))
def digit_product(n):
    if n < 0:
        return "Error! n must be a non-negative integer."
    product = 1
    for digit in str(n):
        product *= int(digit)
    return product
def is_palindrome(n):
    s = str(n)
    return s == s[::-1]
def reverse_number(n):
    if n < 0:
        return "Error! n must be a non-negative integer."
    return int(str(n)[::-1])
def sum_of_squares(n):
    if n < 1:
        return "Error! n must be a positive integer."
    return sum(i**2 for i in range(1, n + 1))
def sum_of_cubes(n):
    if n < 1:
        return "Error! n must be a positive integer."
    return sum(i**3 for i in range(1, n + 1))
def lcm_multiple(numbers):
    from functools import reduce
    if len(numbers) == 0:
        return "Error! Cannot compute LCM of an empty list."
    def lcm(x, y):
        return abs(x * y) // gcd(x, y) if x and y else 0
    return reduce(lcm, numbers)
def gcd_multiple(numbers):
    from functools import reduce
    if len(numbers) == 0:
        return "Error! Cannot compute GCD of an empty list."
    return reduce(gcd, numbers)
def is_perfect_number(n):
    if n < 1:
        return False
    divisors_sum = sum(i for i in range(1, n) if n % i == 0)
    return divisors_sum == n

def abundant_number(n):
    if n < 1:
        return False
    divisors_sum = sum(i for i in range(1, n) if n % i == 0)
    return divisors_sum > n
def deficient_number(n):
    if n < 1:
        return False
    divisors_sum = sum(i for i in range(1, n) if n % i == 0)
    return divisors_sum < n
def amicable_numbers(n):
    def sum_of_divisors(x):
        return sum(i for i in range(1, x) if x % i == 0)
    partner = sum_of_divisors(n)
    if partner != n and sum_of_divisors(partner) == n:
        return (n, partner)
    return None
def collatz_conjecture(n):
    if n <= 0:
        return "Error! Collatz sequence is not defined for non-positive integers."
    sequence = [n]
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        sequence.append(n)
    return sequence
def euler_totient(n):
    if n < 1:
        return "Error! n must be a positive integer."
    count = 0
    for i in range(1, n + 1):
        if gcd(n, i) == 1:
            count += 1
    return count
def catalan_number(n):
    if n < 0:
        return "Error! n must be a non-negative integer."
    return factorial(2 * n) // (factorial(n + 1) * factorial(n))
def bell_number(n):
    if n < 0:
        return "Error! n must be a non-negative integer."
    bell = [[0 for _ in range(n + 1)] for _ in range(n + 1)]
    bell[0][0] = 1
    for i in range(1, n + 1):
        bell[i][0] = bell[i - 1][i - 1]
        for j in range(1, i + 1):
            bell[i][j] = bell[i - 1][j - 1] + bell[i][j - 1]
    return bell[n][0]
def collatz_steps(n):
    if n <= 0:
        return "Error! Collatz sequence is not defined for non-positive integers."
    steps = 0
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        steps += 1
    return steps
def digit_sum(n):
    if n < 0:
        return "Error! n must be a non-negative integer."
    return sum(int(digit) for digit in str(n))
def digit_product(n):
    if n < 0:
        return "Error! n must be a non-negative integer."
    product = 1
    for digit in str(n):
        product *= int(digit)
    return product
def is_palindrome(n):
    s = str(n)
    return s == s[::-1]
def reverse_number(n):
    if n < 0:
        return "Error! n must be a non-negative integer."
    return int(str(n)[::-1])
def sum_of_squares(n):
    if n < 1:
        return "Error! n must be a positive integer."
    return sum(i**2 for i in range(1, n + 1))
def sum_of_cubes(n):
    if n < 1:
        return "Error! n must be a positive integer."
    return sum(i**3 for i in range(1, n + 1))
def lcm_multiple(numbers):
    from functools import reduce
    if len(numbers) == 0:
        return "Error! Cannot compute LCM of an empty list."
    def lcm(x, y):
        return abs(x * y) // gcd(x, y) if x and y else 0
    return reduce(lcm, numbers)
def gcd_multiple(numbers):
    from functools import reduce
    if len(numbers) == 0:
        return "Error! Cannot compute GCD of an empty list."
    return reduce(gcd, numbers)
def is_perfect_number(n):
    if n < 1:
        return False
    divisors_sum = sum(i for i in range(1, n) if n % i == 0)
    return divisors_sum == n
def abundant_number(n):
    if n < 1:
        return False
    divisors_sum = sum(i for i in range(1, n) if n % i == 0)
    return divisors_sum > n
def deficient_number(n):
    if n < 1:
        return False
    divisors_sum = sum(i for i in range(1, n) if n % i == 0)
    return divisors_sum < n
def amicable_numbers(n):
    def sum_of_divisors(x):
        return sum(i for i in range(1, x) if x % i == 0)
    partner = sum_of_divisors(n)
    if partner != n and sum_of_divisors(partner) == n:
        return (n, partner)
    return None
def collatz_conjecture(n):
    if n <= 0:
        return "Error! Collatz sequence is not defined for non-positive integers."
    sequence = [n]
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        sequence.append(n)
    return sequence