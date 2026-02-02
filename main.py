#Python File Organizer

import os
import shutil


document = 0
images = 0
video = 0

file_path = input('Enter the path: ')

for x in os.listdir(file_path):
  filename, file_extension = os.path.splitext(x)

  if file_extension in ['.jpg', '.png', '.jpeg']:

        folder = os.path.join(file_path, "images")

        if not os.path.exists(folder):
            os.makedirs(folder)
        
        shutil.move(os.path.join(file_path, x), folder)
        images += 1

  if file_extension in ['.pdf', '.docx', '.txt']:

        folder = os.path.join(file_path, "documents")

        if not os.path.exists(folder):
            os.makedirs(folder)
        
        shutil.move(os.path.join(file_path, x), folder)
        document += 1

  if file_extension in ['.mp4', '.avi']:

        folder = os.path.join(file_path, "videos")

        if not os.path.exists(folder):
            os.makedirs(folder)
        
        shutil.move(os.path.join(file_path, x), folder)
        video += 1
        
if (document == 0 and images == 0 and video == 0 ):
    print('No files were moved')

else:
    print('Total files moved')
    if document != 0:
        print(f"Documents: {document}")

    if images != 0:
        print(f"Images: {images}")

    if video != 0:
        print(f"Videos: {video}")