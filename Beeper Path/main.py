from karel.stanfordkarel import *

def main():
    # Follow the line of beepers until reaching the end
    while beepers_present():
        move()

# There is no need to edit code beyond this point

if __name__ == '__main__':
    main()