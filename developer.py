from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql
import cv2
import mysql.connector


class Developer:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("face Recognition System")
        
        
        
        title_lbl=Label(self.root,text="DEVELOPER                            ",font=("times new roman",30,"bold"),bg="white",fg="black")
        title_lbl.place(x=0,y=0,width=1530,height=45)
        
        
        
        img_top=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/Facial-recognition.jpg")
        img_top=img_top.resize((1530,710))
        self.photoimg_top=ImageTk.PhotoImage(img_top)
        
        f_lbl=Label(self.root,image=self.photoimg_top)
        f_lbl.place(x=0,y=40,width=1530,height=650)
        
        
        #frame
        main_frame=Frame(f_lbl,bd=2,bg="white")
        main_frame.place(x=850,y=10,width=400,height=500)
        
        img_top1=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/Facial-recognition.jpg")
        img_top1=img_top.resize((200,200))
        self.photoimg_top1=ImageTk.PhotoImage(img_top1)
        
        f_lbl=Label(main_frame,image=self.photoimg_top1)
        f_lbl.place(x=300,y=0,width=200,height=200)

        
        # Developer info
        dep_label=Label(main_frame,text="Hello,my name is Karthik",font=("times new roman",12,"bold"),bg="white")
        dep_label.place(x=0,y=5)
        
        dep_label=Label(main_frame,text="I am fullstack developer",font=("times new roman",12,"bold"),bg="white")
        dep_label.place(x=0,y=40)
        
        
        img2=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/Facial-recognition.jpg")
        img2=img2.resize((395,300))
        self.photoimg2=ImageTk.PhotoImage(img2)
        
        f_lbl=Label(main_frame,image=self.photoimg2)
        f_lbl.place(x=0,y=210,width=395,height=300)
        
        
        
        
        
if  __name__ == "__main__":
    
    root=Tk()
    obj=Developer(root)
    root.mainloop()      