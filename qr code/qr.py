import qrcode
url=input("enter url for qr generator: ")
File_name=input("enter file name you want to save: " )
if not(File_name.endswith(".png") ):
    File_name=File_name+".png"

img = qrcode.make(url)

img.save(File_name)
