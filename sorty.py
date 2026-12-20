import os
#create folders
os.makedirs("images",exist_ok=True)
os.makedirs("pdfs",exist_ok=True)
os.makedirs("docs",exist_ok=True)
os.makedirs("others",exist_ok=True)
#check the directory
l=os.listdir()

for i in l:
    if os.path.isfile(i):
        n,e=os.path.splitext(i)
        if e.lower() == ".png":
            destination=os.path.join("images",i)
            
            if os.path.exists(destination):
                print("already exists")
            else:
                os.rename(i,destination)