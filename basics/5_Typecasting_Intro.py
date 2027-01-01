# %% Typecasting 

# typecasting is the process of converting a variable from one data type to another. In Python, 
# We can perform typecasting using built-in functions like int(), float(), str(), etc.

name = "Bashir"
age = 19 
gpa = 3.5
is_student = True

print (type(name))
print (type(age))
print (type(gpa))
print (type(is_student))
#%% 
gpa= int (gpa) # converting float to int
print(gpa)

age = float (age) # converting int to float
print(age)
#%% 
age = str (age) # converting int to string
print(age)
# Age may appear as a number, but its under the string category which is proven by doing 
print (type(age))

#strings and numbers behave differently, with integers or floats they can be used in arithmatic expressions 
#example
AGE = 20  
AGE+=1 
print (AGE)

#however with strings the case becomes different, when adding anything to a string variable, appropriate quatation marks must be used, and then would the string as it is be inserted to the original string 
#example 
AGE = 20  
AGE = str (AGE)
#if we wanted to add a 1 to it we wouldnt do AGE+=1  becuase only a string can be added to a string so we would do 
AGE+="1"
print (AGE)
#as you can see the number 1 doesnt get added arithmatically but it is placed as is into the original expression making it 201 not 21     
# %%
#When we convert string or any variable to a Boolean, when printed the statments always come back true unless they are empty

name = bool(name) 
print(name)
NAME = ""
NAME = bool(NAME)
print(NAME)
# This is a very simple version to the check in systems which check if a user has entered a username or password, if the user leaves the field empty it will return false and the system will not allow them to log in. 
# 
# Typecasting is important when handeling user input, as user input is always in string format, and we may need to convert it to other data types for processing.
# # %%