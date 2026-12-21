import os
#point script towards downloads
user=os.path.expanduser("~")
target = os.path.join(user,"Downloads")
os.chdir(target)
#script name
script_name = os.path.basename(__file__)
#list of diff file
files={
    "image":[".png",".jpg",".jpeg"],
    "docs":[".docx",".xlsx",".pptx"],
    "zip":[".zip",".zipx",".z01",".z02"],
    "pdf":[".pdf"]
}
#list of things to skip
downloads=[".download",".crdownload",".part",".tmp",".temp"]

#function to move
def move(i,destination,n=0):
            l,m=os.path.split(destination)
            j,k=os.path.splitext(i)
            while os.path.exists(destination):
                n+=1
                destination = os.path.join(l,f"{j}_{n}{k}")
                
            else:
                os.rename(i,destination)

#checking the files in the directory
l=os.listdir()
for i in l:
    if os.path.isfile(i) and i != script_name and not i.startswith("."):
        n,e=os.path.splitext(i)
        if e.lower() not in downloads:
            for j,k in files.items():
                if e.lower() in k:
                    os.makedirs(j,exist_ok=True)
                    destination=os.path.join(j,i)
                    move(i,destination)
                    break
            else:
                os.makedirs("others",exist_ok=True)
                destination=os.path.join("others",i)
                move(i,destination)
