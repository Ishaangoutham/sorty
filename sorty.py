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
    "pdf":[".pdf"],
    "video":[".mp4",".mov",".mkv",".webm"]
}
#list of things to skip
downloads=[".download",".crdownload",".part",".tmp",".temp"]

#function to show
planned_moves=[]
def show(i,destination,n=0):
            l,m=os.path.split(destination)
            j,k=os.path.splitext(i)
            while os.path.exists(destination):
                n+=1
                destination = os.path.join(l,f"{j}_{n}{k}")
                
            else:
                planned_moves.append((i,destination))

#checking the files in the directory
l=os.listdir()
for i in l:
    if os.path.isfile(i) and i != script_name and not i.startswith("."):
        n,e=os.path.splitext(i)
        if e.lower() not in downloads:
            for j,k in files.items():
                if e.lower() in k:
                    destination=os.path.join(j,i)
                    show(i,destination)
                    break
            else:
                destination=os.path.join("others",i)
                show(i,destination)
#print planned moves
if  planned_moves==[] :
    print("nothing to do")
else:
    for i in planned_moves:
        print(f"{i[0]}->{i[1]}")
    choice = input("continue sorting? (y/n):")
    #function to move
    if choice.lower().strip()=="y":
        for i in planned_moves:
            j=os.path.dirname(i[1])
            os.makedirs(j,exist_ok= True)
            os.rename(i[0],i[1])
