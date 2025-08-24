import os
import shutil
from datetime import datetime

src_folder = 'data'
dst_folder = 'backup'

os.makedirs(dst_folder, exist_ok=True)

for filename in os.listdir(src_folder):
    if filename.endswith('.txt'):
        src_path = os.path.join(src_folder, filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        name, ext = os.path.splitext(filename)
        dst_filename = f"{name}_{timestamp}{ext}"
        dst_path = os.path.join(dst_folder, dst_filename)
        shutil.copy2(src_path, dst_path)