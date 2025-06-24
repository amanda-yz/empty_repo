# This function checks if a number is prime.
def is_prime(n):
  """Checks if a number is a prime number."""
  # Prime numbers are greater than 1.
  if n <= 1:
    return False
  # Check for factors from 2 to the square root of n.
  for i in range(2, int(n**0.5) + 1):
    if n % i == 0:
      return False
  return True
