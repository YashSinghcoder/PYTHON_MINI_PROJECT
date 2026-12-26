# we can use both pypdf2 and pymupdf
from PyPDF2 import PdfWriter
merge=PdfWriter()
files=[]
n=int(input(print("enter your number of files ")))
for i in range(0,n):
    name=str(input("enter name of file to be merge "))
    files.append(name)
for file in files:
    merge.append(file)
merge.write("pdf-merge")
merge.close()



