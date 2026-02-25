string = input("Enter your word here:  ")
char = input("Enter the character you want to count here  ")

i = 0
count = 0

while (i < len(string)):
    
    if (string[i] == char):
        count = count + 1
        
    i = i + 1
    
print("The total number of", char, "in the word", string, "is", count)
