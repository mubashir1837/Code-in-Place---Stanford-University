from karel.stanfordkarel import *

def main():
    """
    Build four columns at columns 1, 5, 9, and 13.
    Each column is 5 beepers high.
    """
    # Build first 3 columns and move after each
    build_column()
    move_to_next_column()
    
    build_column()
    move_to_next_column()
    
    build_column()
    move_to_next_column()
    
    # Build the last column (no move after)
    build_column()

def build_column():
    """
    Build a column of 5 beepers at current position.
    """
    turn_left()  # Face North
    
    # Place beeper and move up 4 times
    put_beeper()
    move()
    put_beeper()
    move()
    put_beeper()
    move()
    put_beeper()
    move()
    put_beeper()  # 5th beeper at top
    
    # Return to bottom
    turn_around()
    move()
    move()
    move()
    move()  # Back to bottom
    
    turn_left()  # Face East again

def move_to_next_column():
    """
    Move Karel 4 spaces to the right.
    """
    move()
    move()
    move()
    move()

def turn_around():
    """
    Make Karel turn 180 degrees.
    """
    turn_left()
    turn_left()

if __name__ == '__main__':
    main()