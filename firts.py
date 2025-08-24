from pathlib import Path
import shutil
import os

# Create a new folder
Path("reports").mkdir(exist_ok=True)

# Move a file to the folder
shutil.move("report.csv", "reports/report.csv")

# List all files in the folder
for file in Path("reports").glob("*.csv"):
    print("Found report:", file.name)
