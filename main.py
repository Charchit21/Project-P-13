
file = open("sample.txt", "w")
file.write("Hello!\n")
file.write("This is a file handling program.\n")
file.close()


file = open("sample.txt", "r")
print("Reading file content:")
print(file.read())
file.close()


file = open("sample.txt", "a")
file.write("This line is added using append mode.\n")
file.close()


file = open("sample.txt", "r")
print("\nAfter appending:")
print(file.read())
file.close()


file = open("sample.txt", "r")
print("Current file position:", file.tell())

file.seek(0)
print("File position after seek:", file.tell())

print("\nReading first line only:")
print(file.readline())

file.close()
