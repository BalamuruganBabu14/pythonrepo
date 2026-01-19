#Program to remove whitespace:
strings = []
while True:
    string = input("Enter a string (or 'exit' to quit): ")
    if string == 'exit':
        break
    strings.append(string)
stripped_strings = [string.replace(" ", "") for string in strings]
print("Strings without whitespace:", stripped_strings)

# addedcomments



#Program to capitalize words:
strings = []
while True:
    string = input("Enter a string (or 'exit' to quit): ")
    if string == 'exit':
        break
    strings.append(string)
capitalized_words = [word.capitalize() for word in strings]
print("Capitalized words:", capitalized_words)





# Program to check if a string is a palindrome:
string = input("Enter a string: ")
is_palindrome = True
for i in range(len(string) // 2):
    if string[i] != string[len(string) - 1 - i]:
        is_palindrome = False
        break
if is_palindrome:
    print(f"{string} is a palindrome")
else:
    print(f"{string} is not a palindrome")





text= input("enter a word:")
if text==text[:: -1]:
    print("the stirng is a palindrome.")
else:
    print("the string is not a palindrome.")    
