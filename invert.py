def invert(numbers):
    # Create a new list to store the inverted values
    inverted_numbers = []

    # Loop through each number in the input list
    for num in numbers:
        inverted_numbers.append(-num)  
        # Add the additive inverse

    return inverted_numbers

# Test cases
print(invert([1, 2, 3, 4, 5]))      # Output: [-1, -2, -3, -4, -5]
print(invert([1, -2, 3, -4, 5]))    # Output: [-1, 2, -3, 4, -5]
print(invert([]))                   # Output: []