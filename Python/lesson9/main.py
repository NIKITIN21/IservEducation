from tkinter import *
from PIL import ImageTk, Image
root = Tk()
root.title("Картинки")
root.geometry("800x720")
root.resizable(width=False, height=False)
imgs = {1: Image.open("images/img1.png"),
        2: Image.open("images/img2.png"),
        3: Image.open("images/img3.png"),
        4: Image.open("images/img4.png")}
img_b1 = imgs[1].resize((150,150))
img_b1 = ImageTk.PhotoImage(img_b1)
img_b2 = imgs[2].resize((150,150))
img_b2 = ImageTk.PhotoImage(img_b2)
img_b3 = imgs[3].resize((150,150))
img_b3 = ImageTk.PhotoImage(img_b3)
img_b4 = imgs[4].resize((150,150))
img_b4 = ImageTk.PhotoImage(img_b4)
root.mainloop()