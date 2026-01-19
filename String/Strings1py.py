#Program to concatenate strings:
strings = []
while True:
    string = input("Enter a string (or 'exit' to quit): ")
    if string == 'exit':
        break
    strings.append(string)
result = ''.join(strings)
print("Concatenated string:", result)






#Program to count characters:
strings = []
while True:
    string = input("Enter a string (or 'exit' to quit): ")
    if string == 'exit':
        break
    strings.append(string)
counts = {}
for string in strings: #for elemnt in list
    for char in string: #for char in element
          counts[char] = counts.get(char, 0) + 1
    print("Character counts:")
for char, count in counts.items():
    print(f"{char} : {count}")




#Program to count words:
strings = []
while True:
    string = input("Enter a string (or 'exit' to quit): ")
    if string == 'exit':
        break
    strings.append(string)
word_counts = [len(string.split()) for string in strings]
print("Word counts:", word_counts)
