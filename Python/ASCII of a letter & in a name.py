c = str(input("\nEnter a character: "))
print("The ASCII value of ", c, " is", ord(c))


print("\nEnter a String: ", end="")
text = input()
textlength = len(text)
for char in text:
    ascii = ord(char)
    print(char, "\t", ascii)
