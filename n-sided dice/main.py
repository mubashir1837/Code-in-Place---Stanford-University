import random

def main():
    # Get the number of sides from the user
    sides = int(input("How many sides does your dice have? "))
    
    # Simulate rolling the dice (values from 1 to number of sides)
    roll_result = random.randint(1, sides)
    
    # Print the result
    print(f"Your roll is {roll_result}")

if __name__ == '__main__':
    main()