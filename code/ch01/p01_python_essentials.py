# Program 1.1: Python essentials used throughout this book
# Variables, lists, loops, conditions and functions, applied to a small
# numerical task: growth of money at compound interest.

def compound(principal, rate, years):
    """Return the amount after `years` at annual interest `rate` (e.g. 0.08)."""
    return principal * (1 + rate) ** years

principal = 10000.0      # rupees
rate = 0.08              # 8 percent per year
print("Year   Amount (Rs)")
for year in range(0, 6):
    amount = compound(principal, rate, year)
    print(f"{year:4d}   {amount:10.2f}")

# A while loop: how many years until the money doubles?
years = 0
amount = principal
while amount < 2 * principal:
    amount = amount * (1 + rate)
    years += 1
print("Money doubles after", years, "years")

# A list comprehension and a condition
squares = [k * k for k in range(1, 11)]
even_squares = [s for s in squares if s % 2 == 0]
print("Squares:", squares)
print("Even squares:", even_squares)
