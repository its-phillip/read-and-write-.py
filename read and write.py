# File Read & Write Challenge 🖋️

try:
    # Read from input.txt
    with open("input.txt", "r") as infile:
        content = infile.read()

    # Modify content (convert to uppercase)
    modified_content = content.upper()

    # Write to output.txt
    with open("output.txt", "w") as outfile:
        outfile.write(modified_content)

    print("✅ File has been successfully read, modified, and written to output.txt")

except FileNotFoundError:
    print("❌ input.txt was not found. Please make sure the file exists.")
# 📂 File Read, Write & Error Handling Project

filename = input("Enter the filename you want to read: ")

try:
    # Step 1: Open and read the file
    with open(filename, "r") as infile:
        content = infile.read()

    # Step 2: Process content (convert to uppercase)
    modified_content = content.upper()

    # Step 3: Count words
    word_count = len(content.split())

    # Step 4: Write processed content to output.txt
    with open("output.txt", "w") as outfile:
        outfile.write(modified_content)
        outfile.write("\n\nWord Count: " + str(word_count))

    # Step 5: Success message
    print(f"✅ Success! Processed content written to 'output.txt' with {word_count} words.")

# Error handling
except FileNotFoundError:
    print(f"❌ The file '{filename}' does not exist. Please check the name and try again.")
except PermissionError:
    print(f"⚠️ You don’t have permission to read '{filename}'.")
except Exception as e:
    print(f"⚡ An unexpected error occurred: {e}")
