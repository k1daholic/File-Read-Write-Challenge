import os

# --- Part 1: Ask the user for the input file's name and handle errors ---
def process_file_with_error_handling():
    """
    Prompts for a filename, reads it, converts content to uppercase,
    and writes the result to a new file. Handles FileNotFoundError.
    """
    input_filename = input("Please enter the name of the file to read: ")
    output_filename = "output.txt"

    try:
        # Check if the output file already exists before we proceed.
        # This is good practice to avoid overwriting by accident.
        if os.path.exists(output_filename):
            print(f"Warning: The file '{output_filename}' already exists and will be overwritten.")
        
        # Open the input file for reading and the output file for writing.
        with open(input_filename, 'r') as infile, open(output_filename, 'w') as outfile:
            # --- Part 2: Read, Modify, and Write the file content ---
            content = infile.read()
            modified_content = content.upper()  # Simple modification: convert to uppercase
            outfile.write(modified_content)
        
        print(f"\nSuccess! Content from '{input_filename}' was read, modified, and saved to '{output_filename}'.")

    # This 'except' block handles the specific error if the file doesn't exist.
    except FileNotFoundError:
        print(f"\nError: The file '{input_filename}' was not found. Please check the filename and try again.")
    
    # This 'except' block catches any other unexpected errors during file operations.
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

# Call the main function to run the program.
if __name__ == "__main__":
    process_file_with_error_handling()
