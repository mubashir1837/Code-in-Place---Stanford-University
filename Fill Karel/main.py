from karel.stanfordkarel import *

def main():
    """
    Fill the entire world with beepers.
    """
    # Keep filling rows until no more rows above
    while left_is_clear():
        fill_current_row()
        return_to_first_column()
        move_up_to_next_row()
    
    # Fill the last row
    fill_current_row()

def fill_current_row():
    """
    Fill the current row with beepers.
    """
    # Put beeper at starting position
    put_beeper_if_empty()
    
    # Fill while moving right
    while front_is_clear():
        move()
        put_beeper_if_empty()

def return_to_first_column():
    """
    Return to the first column from the right end.
    """
    turn_around()
    
    # Move all the way back to the left wall
    while front_is_clear():
        move()
    
    # Face East again for next row
    turn_around()

def move_up_to_next_row():
    """
    Move up one row through the first column.
    """
    turn_left()    # Face North
    move()         # Move up
    turn_right()   # Face East for next row

def put_beeper_if_empty():
    """
    Place a beeper if there isn't one already.
    """
    if no_beepers_present():
        put_beeper()

def turn_around():
    turn_left()
    turn_left()

def turn_right():
    for i in range(3):
        turn_left()

if __name__ == '__main__':
    main()