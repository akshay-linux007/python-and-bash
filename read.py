# Read from a File Program

# Open the file in read mode
file = open("output.txt", "r")

# Read the entire content of the file
content = file.read()

# Close the file
file.close()

# Print the content
print("File content:")
print(content)
