def main():
    color = input("A color:")
    adjective = input("An adjective:")
    goal = input("A goal you would like to achieve: ")

    story = f"At dawn the sky turned {color}, and the air felt {adjective}. I decided today I will finally {goal}."
    print(story)

if __name__ == "__main__":
    main()