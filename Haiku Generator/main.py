from ai import call_gpt

def main():
    # Get user input
    name = input("Enter your name: ")
    topic = input("Enter a topic: ")
    
    print("Creating your haiku...\n")
    
    # Create the prompt for GPT
    prompt = f"""
    Create a haiku based on the following information:
    - Name: {name}
    - Topic: {topic}
    
    A haiku is a Japanese poem with three lines:
    - First line: 5 syllables
    - Second line: 7 syllables
    - Third line: 5 syllables
    
    The haiku should incorporate both the name and the topic naturally.
    It should evoke a clear, simple image and create a quiet, thoughtful feeling.
    
    Return ONLY the haiku itself with no additional text or explanations.
    Format it exactly like this example:
    Name does something,
    Description continues here,
    Final line completes.
    """
    
    # Call GPT to generate the haiku
    response = call_gpt(prompt)
    
    # Print the result
    print(response)

if __name__ == "__main__":
    main()