# TODO: Add a line below that will read the mark from the user
# using the input function. Remember to convert it to float using
# the function float(). Finally, remember to store this in a 
# variable: mark = ....
mark = int(input("enter a given mark: "))

# TODO: Now create an if statement below that will check all
# the possibilities and print the classification accordingly.
# You will need to use the "if", "elif" and "else" we learnt.
# We provide an example for grade "A". This conditional 
# will check if the mark is between 8 and 10 (inclusive) and
# if so will print "A". Un-comment the lines below and 
# complete the code. To un-comment in Visual Studio Code 
# you can select the lines of interest and hit 
# "CTRL + /" on Windows or "CMD + /" on macOS (or simply
# remove the # and trailing white space from the lines below)

if mark >= 8 and mark <= 10:
        print('Student grade: A')
elif mark >= 5 and mark <= 7:
     print('Student grade: B')
elif mark >= 4 and mark < 6:
     print('Student grade: C')
elif mark >= 1 and mark <= 3:
     print('Student grade: F')
else:
     print('Wrong input: value must be between 1 and 10')
