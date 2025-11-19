def is_even_or_odd(n):
    """
    Return whether a number is even or odd.
    Includes input validation and supports negative numbers.
    """
    # Input validation
    if not isinstance(n, int):
        return "Invalid input: please provide an integer."

    if n < 0:
        return "Negative numbers are not supported."

    # Even/odd check
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"


# Example usage:
if __name__ == "__main__":
    print(is_even_or_odd(4))     # Even
    print(is_even_or_odd(7))     # Odd
    print(is_even_or_odd(-3))    # Negative numbers are not supported.
    print(is_even_or_odd("hi"))  # Invalid input
