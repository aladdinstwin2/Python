# input() = A function that allows user input
# it returns the entered data as a sting variable
# When you do these inputs you must assign a variable to it, 
# and something for the program to do so i assigned it under the name variable,
# where i placed a prompt for the user to answer, then something the prompt to do once it has the user input
name = input("What is your name?: ")
age = input ("How old are you?: ") 
print (f"Hello {name}!")
print (f"You are {age} years old")

#lets say we need to do some math with the age variable, we would need to convert it into an integer using the int() function
age = int(age)
age+=1 
print (f" Happy Birthday {name}! You are now {age} years old!")
#while this is a way to do it, to make sure that the user input is returned as a integer we could also do 
AGE= int(input("How old are you?: ")) 
AGE+=1 
print (f"Happy birthday {name}! You are now {AGE} old!")
#This makes the lines shorter, more readable and does the exact same job as the previous code