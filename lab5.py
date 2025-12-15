from fractions import Fraction
from collections import deque

def fractions_generator():
    
    yield Fraction(0, 1)
    
    queue = deque([Fraction(1, 1)])
    
    yield Fraction(1, 1)
    yield Fraction(-1, 1)
    
    while True:
        current = queue[0]
        
        left = Fraction(current.numerator, current.numerator + current.denominator)
        queue.append(left)
        yield left
        yield -left
        
        right = Fraction(current.numerator + current.denominator, current.denominator)
        queue.append(right)
        yield right
        yield -right
        
        queue.popleft()

if __name__ == "__main__":
    gen = fractions_generator()
    print("Rational Numbers Generator")
    print("First 20 numbers demonstration:")
    
    for i in range(20):
        val = next(gen)
        print(f"{i+1}: {val}")