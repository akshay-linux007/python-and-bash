# Write to a File Program

# Open a file named "output.txt" in write mode
file = open("output.txt", "w")

# Write some content to the file
file.write("Hello, this is a sample text written to a file.\n")
file.write("This is the second line of the file.\n")
file.write("File handling in Python is simple and powerful!")

# Close the file
file.close()

print("Content has been written to output.txt")
