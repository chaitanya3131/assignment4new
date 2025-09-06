try:
    with open("sample.txt","r+") as file:
        a=file.readlines()
        m=1
        for i in a:
            print("Line ",m,": ",a)
            m+=1

except FileNotFoundError:
    print("Error: The file 'sample.text' not found")
    
