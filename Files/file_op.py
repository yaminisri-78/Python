# File I/O operations
# it can be used to perform operations on files like read, write, etc
# types --
# text files -- txt,docx,log,etc
# binary files -- mp4,mov,png,jpeg,etc

# open, read, close 
#open
f = open(r"C:\Users\yamin\OneDrive\Desktop\Python\Files\demo.txt","r") # opening

data = f.readline()
print(data)

data = f.read() # reading
print(data)

print(type(data))
f.close() # closing