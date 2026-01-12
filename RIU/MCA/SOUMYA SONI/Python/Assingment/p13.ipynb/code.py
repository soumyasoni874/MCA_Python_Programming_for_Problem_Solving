def read_file(filename):
    try:
        # Try opening the file
        with open(filename, 'r') as file:
            content = file.read()
            print("File content:\n", content)
    except FileNotFoundError:
        # Handle case when file does not exist
        print("Error: The file does not exist.")
    except PermissionError:
        # Handle case when file cannot be accessed
        print("Error: You do not have permission to read this file.")
    finally:
        # This will run no matter what
        print("File read attempt completed.")

# Example usage:
read_file("example.txt")
