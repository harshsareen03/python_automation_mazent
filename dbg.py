print('hi')

def remove_txt_files(directory):
    """
    Removes all .txt files in the specified directory.

    Args:
        directory (str): The path to the directory to scan.
    """
    try:
        files = os.listdir(directory)
    except FileNotFoundError:
        print(f"Directory '{directory}' not found.")
        return
    except PermissionError:
        print(f"Permission denied to access '{directory}'.")
        return

    for filename in files:
        file_path = os.path.join(directory, filename)
        if filename.endswith('.txt'):
            try:
                os.remove(file_path)
                print(f"Removed {filename}")
            except Exception as e:
                print(f"Failed to remove {filename}: {e}")
        else:
            print(f"Skipped {filename}, not a .txt file")
            # Additional handling for non-txt files can be added here

