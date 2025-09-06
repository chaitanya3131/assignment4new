try:
    with open(r"output.txt", "r+") as file:
        file.read()
        file.seek(0)
        data=input('Enter the text that write to file:')
        file.write(data)
        print("Data successfully written to the output.txt")
    with open(r"output.txt", "a+") as file1:
        data1=input('Enter additional data to append in file: ')
        file1.write(data1)
    print("Final content of output.txt: ")
    obj=open("output.txt","r")
    content=obj.read()
    print(content)
    obj.close()
except FileNotFoundError:
    print("file not found")
  