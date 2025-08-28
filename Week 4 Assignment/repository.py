def file_read_write():
    # Ask user for filename
    filename = input("Enter the filename to read: ")

    try:
        # Try opening the file for reading
        with open(filename, "r") as file:
            content = file.read()
        
        # Modify the content (example: make everything uppercase)
        modified_content = content.upper()

        # Create a new file to store modified content
        new_filename = "modified_" + filename
        with open(new_filename, "w") as new_file:
            new_file.write(modified_content)

        print(f"File has been modified and saved as '{new_filename}'")

    except FileNotFoundError:
        print(" Error: The file does not exist.")
    except PermissionError:
        print(" Error: You do not have permission to read this file.")
    except Exception as e:
        print(f" Unexpected error: {e}")


# Run the program
file_read_write()
