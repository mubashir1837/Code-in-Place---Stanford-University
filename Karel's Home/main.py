from karel.stanfordkarel import *

def main():
    # Move to the beeper
    move_to_beeper()
    
    # Pick up the beeper
    pick_beeper()
    
    # Return to starting position
    return_to_start()

def move_to_beeper():
    """
    Moves Karel from her starting position to the beeper outside the house.
    """
    # Move through the house to the doorway
    move()
    move()
    
    # Turn right to face the door opening
    turn_right()
    move()
    
    # Turn left to exit through the door
    turn_left()
    move()

def return_to_start():
    """
    Returns Karel to her starting position inside the house.
    """
    # Turn around to face back toward the house
    turn_around()
    
    # Retrace steps back into the house
    move()          # Back through door
    turn_right()    # Turn into house
    move()          # Move into house
    turn_left()     # Face west
    move()          # Move to starting corner
    move()          # Final move to starting position
    
    # Turn to face east (original starting direction)
    turn_around()

def turn_right():
    """
    Turns Karel 90 degrees to the right.
    """
    turn_left()
    turn_left()
    turn_left()

def turn_around():
    """
    Turns Karel 180 degrees around.
    """
    turn_left()
    turn_left()

# Don't edit these next two lines
if __name__ == '__main__':
    main()