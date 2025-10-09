total = 0

# TODO: complete the for loop, how would you make it to iterate 10 times?
for i in range (1,11):
    # TODO: read the input from the user and store it in the variable mark; 
    # remember to convert it to integer.
    mark = int(input("enter a variable mark: "))

    # Here we simply update the total to include the new mark. 
    # We assume the input will always be valid.
    total = total + mark

    if mark >= 8 and mark <= 10:
        print(f'Student {i} grade: A')
    elif mark >= 5 and mark <= 7:
         print(f'Student {i} grade: B')
    elif mark >= 4 and mark <= 6:
         print(f'Student {i} grade: C')
    elif mark >=1 and mark <= 3:
        print(f'Student {i} grade: F')

mean = total / 10
# TODO: the f-string needs updating; replace ___ with 
# the appropriate variable.
print(f'The mean of the class is {mean}')
