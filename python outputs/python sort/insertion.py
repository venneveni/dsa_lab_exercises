# ask the user for numbers, split them, and turn them into integers
userInput = list(map(int, input("Enter element/s: ").split())) 
# get how many items are in the list
lengthList = len(userInput) 
# go through the list starting from the second element
for i in range(1, lengthList): 
    print("\n", i)
    print(userInput)
    # this is the value we want to place in its correct position
    currentValue = userInput[i]
    indexNum = i
    
    #store the current value to be compared with the sorted sublist on the left
    
    # check the elements to the left of currentValue to find where it fits
    for j in range(i-1, -1, -1): 
        # if an element on the left is bigger, push it one step to the right
        if userInput[j] > currentValue: 
            userInput[j+1] = userInput[j]
            indexNum = j # update the correct position for currentValue
        else:
         # stop if we find a value smaller or equal — it's the right spot
            break
     # put currentValue into its correct position
    userInput[indexNum] = currentValue 

print("\nSorted list: ", userInput)