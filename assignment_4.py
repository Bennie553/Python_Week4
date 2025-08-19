def file_read_write():
    # Ask the user for the input file name
    input_file = input("Enter the name of the file to read: ")

    try:
        # Try to open and read the file
        with open(input_file, "r") as f:
            content = f.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Write the modified content to a new file
        input_file = "modified_" + input_file
        with open(input_file, "w") as f:
            f.write(modified_content)

        print(f"✅ Modified content written to '{input_file}'")

    except FileNotFoundError:
        print("❌ Error: The file was not found.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Run the program
file_read_write()
