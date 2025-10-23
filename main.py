from tkinter import*
from tkinter import ttk
import tkinter
import tkinter.messagebox
from PIL import Image,ImageTk
import os
from time import strftime
from datetime import datetime
from student import Student
from train import Train
from face_recognition import Face_Recognition
from attendance import Attendance
from developer import Developer
from help import Help

class Face_Recognition_System:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("face Recognition System")
        
        #first image
        img=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/PureWhite.png")
        img=img.resize((2000,710))
        self.photoimg=ImageTk.PhotoImage(img)
        
        f_lbl=Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0,width=2000,height=130)
        
        
        #second image
        #img1=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/PureWhite.png")
        #img1=img1.resize((500,140))
        #self.photoimg1=ImageTk.PhotoImage(img1)
        
        #f_lbl=Label(self.root,image=self.photoimg1)
        #f_lbl.place(x=500,y=0,width=500,height=130)
        
        
        #third image
        #img2=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/PureWhite.png")
        #img2=img2.resize((500,140))
        #self.photoimg2=ImageTk.PhotoImage(img2)
        
        #f_lbl=Label(self.root,image=self.photoimg2)
        #f_lbl.place(x=1000,y=0,width=500,height=130)
        
        
        #bg image
        img3=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/PureWhite.png")
        img3=img3.resize((1530,710))
        self.photoimg3=ImageTk.PhotoImage(img3)
        
         
        bg_img=Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=50,width=1530,height=810)
        
        
        title_lbl=Label(bg_img,text="ATTENDANCE USING FACE RECOGNITION                         ",font=("times new roman",30,"bold"),bg="white",fg="black")
        title_lbl.place(x=0,y=0,width=1530,height=45)
        
        #========================= time ===================================
        
        def time():
                string=strftime('%H:%M:%S %p')
                lbl.config(text=string)
                lbl.after(1000,time)
        lbl=Label(title_lbl,font=('times new roman',14,'bold'),background='white',foreground='blue')
        lbl.place(x=0,y=0,width=110,height=50)
        time()        
        
        #student button
        img4=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/Stud.png")
        img4=img4.resize((200,200))
        self.photoimg4=ImageTk.PhotoImage(img4)

        b1=Button(bg_img,image=self.photoimg4,command=self.student_details,cursor="hand2")
        b1.place(x=100,y=60,width=200,height=200)
        
        b1_1=Button(bg_img,text="STUDENT INFO" ,cursor="hand2",command=self.student_details,font=("times now roman",15,"bold"),bg="dark blue",fg="white")
        b1_1.place(x=100,y=220,width=200,height=40)
        
        
        #face detect button
        img5=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/faceDetect.jpeg")
        img5=img5.resize((250,200))
        self.photoimg5=ImageTk.PhotoImage(img5)

        b2=Button(bg_img,image=self.photoimg5,cursor="hand2",command=self.face_data)
        b2.place(x=400,y=60,width=200,height=200)
        
        b2_2=Button(bg_img,text="FACE DETECT",cursor="hand2",command=self.face_data,font=("times now roman",15,"bold"),bg="darkblue",fg="white")
        b2_2.place(x=400,y=220,width=200,height=40)
        
        
        #ATTENDACE face button
        img6=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/attnd.png")
        img6=img6.resize((250,200))
        self.photoimg6=ImageTk.PhotoImage(img6)

        b3=Button(bg_img,image=self.photoimg6,cursor="hand2",command=self.attendance_data)
        b3.place(x=700,y=60,width=200,height=200)
        
        b3_3=Button(bg_img,text="ATTENDANCE",cursor="hand2",command=self.attendance_data,font=("times now roman",15,"bold"),bg="darkblue",fg="white")
        b3_3.place(x=700,y=220,width=200,height=40)
        
        
        #help face button
        img7=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/helpcentre.png")
        img7=img7.resize((250,200))
        self.photoimg7=ImageTk.PhotoImage(img7)

        b3=Button(bg_img,image=self.photoimg7,cursor="hand2",command=self.help_data)
        b3.place(x=1000,y=60,width=200,height=200)
        
        b3_3=Button(bg_img,text="HELP",cursor="hand2",command=self.help_data,font=("times now roman",15,"bold"),bg="darkblue",fg="white")
        b3_3.place(x=1000,y=220,width=200,height=40)
        
        
        #train face button
        img8=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/train.jpeg")
        img8=img8.resize((250,200))
        self.photoimg8=ImageTk.PhotoImage(img8)

        b3=Button(bg_img,image=self.photoimg8,cursor="hand2",command=self.train_data)
        b3.place(x=100,y=300,width=200,height=200)
        
        b3_3=Button(bg_img,text="TRAIN",cursor="hand2",command=self.train_data,font=("times now roman",15,"bold"),bg="darkblue",fg="white")
        b3_3.place(x=100,y=460,width=200,height=40)
        
        
        
        #photoes face button
        img9=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/photoes.png")
        img9=img9.resize((200,150))
        self.photoimg9=ImageTk.PhotoImage(img9)

        b3=Button(bg_img,image=self.photoimg9,cursor="hand2",command=self.open_img)
        b3.place(x=400,y=300,width=200,height=200)
        
        b3_3=Button(bg_img,text="PHOTOS",cursor="hand2",command=self.open_img,font=("times now roman",15,"bold"),bg="darkblue",fg="white")
        b3_3.place(x=400,y=460,width=200,height=40)
        
        
         #developer face button
        img10=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/developer.png")
        img10=img10.resize((200,200))
        self.photoimg10=ImageTk.PhotoImage(img10)

        b3=Button(bg_img,image=self.photoimg10,cursor="hand2",command=self.developer_data)
        b3.place(x=700,y=300,width=200,height=200)
        
        b3_3=Button(bg_img,text="DEVELOPER",cursor="hand2",command=self.developer_data,font=("times now roman",15,"bold"),bg="darkblue",fg="white")
        b3_3.place(x=700,y=460,width=200,height=40)
        
        
         #exit face button
        img11=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/exit.png")
        img11=img11.resize((250,200))
        self.photoimg11=ImageTk.PhotoImage(img11)

        b3=Button(bg_img,image=self.photoimg11,cursor="hand2",command=self.iExit)
        b3.place(x=1000,y=300,width=200,height=200)
        
        b3_3=Button(bg_img,text="EXIT",cursor="hand2",command=self.iExit,font=("times now roman",15,"bold"),bg="darkblue",fg="white")
        b3_3.place(x=1000,y=460,width=200,height=40)
        
        
    def open_img(self):
        os.startfile("data")
        
    def iExit(self):
            self.iExit=tkinter.messagebox.askyesno("Face Recognition","Are you sure to EXIT",parent=self.root)
            
            if self.iExit>0:
                    self.root.destroy()
            else:
                    return
    
       # ======================== Function Buttons=========================================
       
       
    def student_details(self):
            self.new_window=Toplevel(self.root)
            self.app=Student(self.new_window)
            
    def train_data(self):
            self.new_window=Toplevel(self.root)
            self.app=Train(self.new_window)
            
    def face_data(self):
            self.new_window=Toplevel(self.root)
            self.app=Face_Recognition(self.new_window)
           
    def attendance_data(self):
            self.new_window=Toplevel(self.root)
            self.app=Attendance(self.new_window)
            
    def developer_data(self):
            self.new_window=Toplevel(self.root)
            self.app=Developer(self.new_window)            
            
  
    def help_data(self):
            self.new_window=Toplevel(self.root)
            self.app=Help(self.new_window)            
        
        
        
        
        
        
        
        
        
        
 
 
        
if __name__ == "__main__":
    root=Tk()
    obj=Face_Recognition_System(root)
    root.mainloop()