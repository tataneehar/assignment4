with open("output.txt","w") as file:
    text=input("Enter the text to write to the file: ")
    file.write(text+"\n")
with open("output.txt","a") as file:
    text=input("Enter additional text to append:  ")
    file.write(text)
print("Final content of output.txt: ")
with open("output.txt","r") as file:
    content=file.read()
    print(content)