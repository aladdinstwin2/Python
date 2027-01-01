#Madlibs Game
# Madlibs is a story game where one player prompts another for a list of words to substitute for blanks in a story before reading aloud. The result is often comical due to the strange word combinations.
# Some of the words that are asked for are adjectives, nouns, verbs, adverbs, etc. The player who prompts for the words does not know the story and so does not know what the words will be used for. The player who writes the story does not know what words will be provided and so must write a story that can accommodate a wide variety of responses.
# Not all code would of been previously covered, some was added on later to upgrade the orignial game to mae it more entertaining for the demographic of children 
print("Welcome to the Madlibs Game!")
print("Please answer the following questions to create your story.")

import random

story_number = random.randint(1, 5)   # picks 1, 2, 3, 4 or 5

if story_number == 1:
    adjective1 = input("Enter an ADJECTIVE (a describing word, like smelly or fluffy): ")
    noun1 = input("Enter a NOUN (a person, place or thing, like dog or toilet): ")
    adjective2 = input("Enter an ADJECTIVE (a describing word, like smelly or fluffy): ")
    verb1 = input("Enter a VERB ending in -ing (an action word, like dancing or burping): ")
    adjective3 = input("Enter an ADJECTIVE (a describing word, like smelly or fluffy): ")

    print(f"Today I went to a {adjective1} zoo.")
    print(f"In an exhibit, I saw a {noun1}.")
    print(f"The {noun1} was {adjective2} and {verb1}.")
    print("Then it stole my hat, put it on and demanded to see the manager.")
    print(f"The manager was also a {noun1}, so I did not get my hat back.")
    print(f"I was {adjective3}!")

elif story_number == 2:
    adjective1 = input("Enter an ADJECTIVE (a describing word, like smelly or fluffy): ")
    noun1 = input("Enter a NOUN (a person, place or thing, like dog or toilet): ")
    noun2 = input("Enter a NOUN (a person, place or thing, like dog or toilet): ")
    verb1 = input("Enter a VERB that already happened (an action word, like jumped or sneezed): ")
    adjective2 = input("Enter an ADJECTIVE (a describing word, like smelly or fluffy): ")

    print(f"For my birthday, Grandma baked me a {adjective1} cake.")
    print(f"When I cut it open, out jumped a {noun1} holding a {noun2}.")
    print(f"It {verb1} across the table and landed face first in the icing.")
    print("Grandma said, 'Oh good, I was wondering where I left that.'")
    print(f"It was the most {adjective2} party ever, and nobody has been back since.")

elif story_number == 3:
    adjective1 = input("Enter an ADJECTIVE (a describing word, like smelly or fluffy): ")
    noun1 = input("Enter a NOUN (a person, place or thing, like dog or toilet): ")
    verb1 = input("Enter a VERB that already happened (an action word, like jumped or sneezed): ")
    noun2 = input("Enter a PLURAL NOUN (more than one thing, like bananas or frogs): ")
    adjective2 = input("Enter an ADJECTIVE (a describing word, like smelly or fluffy): ")

    print(f"My new teacher is very {adjective1}.")
    print(f"On the first day, she rode into class on a giant {noun1}.")
    print(f"She {verb1} on the desk and yelled, 'No homework, only {noun2}!'")
    print(f"We had to count {noun2} until lunch. I got up to four million.")
    print(f"The principal walked in, looked {adjective2}, and walked straight back out.")

elif story_number == 4:
    noun1 = input("Enter a NOUN (a person, place or thing, like dog or toilet): ")
    adjective1 = input("Enter an ADJECTIVE (a describing word, like smelly or fluffy): ")
    verb1 = input("Enter a VERB that already happened (an action word, like jumped or sneezed): ")
    noun2 = input("Enter a NOUN (a person, place or thing, like dog or toilet): ")
    adjective2 = input("Enter an ADJECTIVE (a describing word, like smelly or fluffy): ")

    print(f"Last night a spaceship shaped like a {noun1} landed in my backyard.")
    print(f"A {adjective1} alien climbed out and {verb1} right into the clothesline.")
    print(f"'Take me to your {noun2},' it said, wearing my dad's undies as a hat.")
    print("I gave it a sausage roll instead, and it cried with joy.")
    print(f"Now it lives in the shed and will only answer to '{adjective2} Kevin'.")

else:
    adjective1 = input("Enter an ADJECTIVE (a describing word, like smelly or fluffy): ")
    noun1 = input("Enter a NOUN (a person, place or thing, like dog or toilet): ")
    verb1 = input("Enter a VERB ending in -ing (an action word, like dancing or burping): ")
    noun2 = input("Enter a PLURAL NOUN (more than one thing, like bananas or frogs): ")
    adjective2 = input("Enter an ADJECTIVE (a describing word, like smelly or fluffy): ")

    print(f"I got a job as a {adjective1} pirate.")
    print(f"The captain's parrot was actually a {noun1} with feathers glued on.")
    print(f"We spent all week {verb1} in search of treasure.")
    print(f"When we finally opened the chest, it was full of {noun2} and one old sock.")
    print(f"The captain sniffed the sock and said it was {adjective2}. Then he fainted.")

