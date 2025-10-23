from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql
import cv2
import mysql.connector


class Help:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("face Recognition System")
        
        
        
        title_lbl=Label(self.root,text="HELP DESK                           ",font=("times new roman",30,"bold"),bg="white",fg="black")
        title_lbl.place(x=0,y=0,width=1530,height=45)
        
        
        
        img_top=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/Facial-recognition.jpg")
        img_top=img_top.resize((1530,710))
        self.photoimg_top=ImageTk.PhotoImage(img_top)
        
        f_lbl=Label(self.root,image=self.photoimg_top)
        f_lbl.place(x=0,y=40,width=1530,height=650)
        
        dep_label=Label(f_lbl,text="Hello,my name is Karthik",font=("times new roman",12,"bold"),bg="white")
        dep_label.place(x=550,y=400)
        
        
        
        
if  __name__ == "__main__":
    
    root=Tk()
    obj=Help(root)
    root.mainloop()  