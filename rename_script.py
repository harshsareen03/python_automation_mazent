import os

downloads_folder = os.path.expanduser("~/downloads")

for filename in os.listdir(downloads_folder):
    file_path = os.path.join(downloads_folder, filename)
    if os.path.isfile(file_path) and not filename.startswith("renamed_"):
        new_name = "renamed_" + filename
        new_path = os.path.join(downloads_folder, new_name)
        os.rename(file_path, new_path)