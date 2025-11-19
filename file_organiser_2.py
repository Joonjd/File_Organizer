import os
import shutil

path = input("Enter Path: ")

pdf_pth  = os.path.join(path, "PDF")
img_pth  = os.path.join(path, "IMAGE")
doc_pth  = os.path.join(path, "DOCS")
zip_pth  = os.path.join(path, "ZIP")
misc_pth = os.path.join(path, "MISC")

os.makedirs(pdf_pth, exist_ok=True)
os.makedirs(img_pth, exist_ok=True)
os.makedirs(doc_pth, exist_ok=True)
os.makedirs(zip_pth, exist_ok=True)
os.makedirs(misc_pth, exist_ok=True)

files = os.listdir(path)

for x in files:
    fpath = os.path.join(path, x)

    if os.path.isfile(fpath):

        if x.lower().endswith(".pdf"):
            shutil.move(fpath, os.path.join(pdf_pth, x))

        elif x.lower().endswith((".jpg", ".jpeg", ".png")):
            shutil.move(fpath, os.path.join(img_pth, x))

        elif x.lower().endswith(".docx"):
            shutil.move(fpath, os.path.join(doc_pth, x))

        elif x.lower().endswith(".zip"):
            shutil.move(fpath, os.path.join(zip_pth, x))

        else:
            shutil.move(fpath, os.path.join(misc_pth, x))

print("Task successfully executed")