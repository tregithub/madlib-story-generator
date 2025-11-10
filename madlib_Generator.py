import re

# generates a mad lib story after asking user for input to fill in the blanks
# does this by reading text file and printing a modified version

def storyCreation(storyChoice: int):

    if storyChoice == 1:
        with open("story1.txt", "r") as file:
            story = file.read()
    if storyChoice == 2:
        with open("story2.txt", "r") as file:
            story = file.read()
    if storyChoice == 3:
        with open("story3.txt", "r") as file:
            story = file.read()

    fillers = re.findall(r"{(.*?)}", story)

    # using list to store user input in order
    userWords = []
    for filler in fillers:
        word = input(f"Give me a {filler}: ")
        userWords.append(word)
        print("\n")

    storySub = re.sub(r"{.*?}", "{}", story)
    finalStory = storySub.format(*userWords)
    print("Here's your story!\n")
    print(finalStory)

def main():
    print("Welcome to the Madlib story generator!\n")

    print("Choose a story:\n1. Hunting Expedition\n2. Gameshow\n3. Cooking Recipe\n")
    storyChoice = 0
    while storyChoice not in (1, 2, 3):
        storyChoice = int(input("Enter the number of the story you want: "))
        if storyChoice not in (1, 2, 3):
            print("\nInvalid input. Try again.\n")
    storyCreation(storyChoice)

if __name__ == "__main__":
    main()