from karel.stanfordkarel import *

"""
File: main.py
--------------------
When you finish writing this file, Karel should be able to find
the midpoint
"""
def face_east():
    while not_facing_east():
        turn_left()


def turn_around():
    turn_left()
    turn_left()

def remove_end_beeper():
    while no_beepers_present():
        move()
    pick_beeper()
    move()
    if no_beepers_present():
        turn_around()
        move()
        put_beeper()
    while front_is_clear():
        move()
    turn_around()

def main():
    put_beeper()
    while front_is_clear():
        move()
        put_beeper()
    turn_around()
    
    for i in range(11):
        remove_end_beeper()  
    while no_beepers_present():
        move()
    face_east()



if __name__ == '__main__':
    main()