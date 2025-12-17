DOG_YRS_MULTIPLIER = 7.18  

def main():
    # Get input from user and convert to float
    calendar_years = float(input("Enter an age in calendar years: "))
    
    # Calculate dog years
    dog_years = calendar_years * DOG_YRS_MULTIPLIER
    
    # Print the result
    print(f"That's {dog_years} in dog years!")


# There is no need to edit code beyond this point
if __name__ == '__main__':
    main()