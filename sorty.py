import os
#create folders
os.makedirs("images",exist_ok=True)
os.makedirs("pdfs",exist_ok=True)
os.makedirs("docs",exist_ok=True)
os.makedirs("others",exist_ok=True)

#script name
script_name = os.path.basename(__file__)

#list of diff file

limage = [".png",".jpg",".jpeg"]
ldocs = [".docx",".xlsx",".pptx"]

#function to move
def move(i,destination):
            if os.path.exists(destination):
                print(i,": already exists")
            else:
                os.rename(i,destination)

#checking the files in the directory
l=os.listdir()
for i in l:
    if os.path.isfile(i) and i != script_name:
        n,e=os.path.splitext(i)
        if e.lower() in limage:
            destination=os.path.join("images",i)
            move(i,destination)
        elif e.lower() in ldocs:
            destination = os.path.join("docs",i)
            move(i,destination)
        elif e.lower() == ".pdf":
            destination=os.path.join("pdfs",i)
            move(i,destination)
        else:
            destination=os.path.join("others",i)
            move(i,destination)
