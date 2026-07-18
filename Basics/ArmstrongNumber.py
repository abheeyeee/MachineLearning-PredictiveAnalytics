def is_armstrong_number(number):
    # Convert the number to a string to easily access each digit
    num_str = str(number)
    # Get the number of digits
    num_digits = len(num_str)
    
    # Initialize sum variable
    sum_of_powers = 0
    
    # Loop through each digit
    for digit in num_str:
        sum_of_powers += int(digit) ** num_digits
    
    # Check if the sum is equal to the original number
    return sum_of_powers == number

# Test the function
num = int(input("Enter a number: "))
if is_armstrong_number(num):
    print(f"{num} is an Armstrong number.")
else:
    print(f"{num} is not an Armstrong number.")
