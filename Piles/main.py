from karel.stanfordkarel import *

# File: piles.py
# -----------------------------
# The warmup program defines a "main"
# function which should make Karel
# pick up all the beepers in the world.
def main():
    move()
    """
    Clear all beepers from the first row.
    """
    # Keep moving until hitting a wall
    while front_is_clear():
        # Clear current spot
        while beepers_present():
            pick_beeper()
        move()
    
    # Clear the last spot (at the wall)
    while beepers_present():
        pick_beeper()
   
# don't edit these next two lines
# they tell python to run your main function
if __name__ == '__main__':
    main()