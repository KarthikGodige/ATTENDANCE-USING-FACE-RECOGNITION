from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql

import mysql.connector
import cv2
import os
import numpy as np



class Login:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1500x800+0+0")
        self.root.title("Login")
        self.root.configure(bg="#fff")
        
        img=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/PureWhite.png")
        img=img.resize((2000,100))
        self.photoimg=ImageTk.PhotoImage(img)
        
        f_lbl=Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0,width=2000,height=100)
        
        frame=Frame(self.root,bg="black")
        frame.place(x=410,y=100,width=340,height=450)
        
        img1=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images\1111.png")
        img1=img1.resize((100,100))
        self.photoImage1=ImageTk.PhotoImage(img1)
        lblimg1=Label(image=self.photoImage1,bg="black",borderwidth=0)
        lblimg1.place(x=500,y=0,width=100,height=300)
        
        get_str=Label(frame,text="Get Started",font=("times new roman",20,"bold"),fg="white")
        get_str.place(x=95,y=100)
        
        
        
        
        
if  __name__ == "__main__":
    
    root=Tk()
    obj=Login(root)
    root.mainloop()