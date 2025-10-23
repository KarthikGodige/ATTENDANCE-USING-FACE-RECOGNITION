from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql
from time import strftime
from datetime import datetime

import mysql.connector
import cv2
import os
import numpy as np



class Face_Recognition:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("face Recognition System")
        
        
        title_lbl=Label(self.root,text="FACE RECOGNITION                       ",font=("times new roman",30,"bold"),bg="white",fg="black")
        title_lbl.place(x=0,y=0,width=1530,height=45)
        
        
        
        # 1st image
        img_top=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/Facial-recognition.jpg")
        img_top=img_top.resize((1530,710))
        self.photoimg_top=ImageTk.PhotoImage(img_top)
        
        f_lbl=Label(self.root,image=self.photoimg_top)
        f_lbl.place(x=0,y=40,width=1530,height=650)
        
        
        
         #======================button====================
        
        b1_1=Button(f_lbl,text="FACE RECOGNITION" ,cursor="hand2",font=("times now roman",18,"bold"),bg="red",fg="white",command=self.face_recog)
        b1_1.place(x=700,y=300,width=300,height=40)
        
        #================attendance================================
    def mark_attendance(self,P,i,d):
        with open("karthik.csv","r+",newline="\n") as f:
            
            myDataList=f.readlines()
            name_list = []
            
            name_list=[]
            for line in myDataList:
                entry=line.split((","))  
                name_list.append(entry[0])
            
            if ((P not in name_list) and (i not in name_list) and (d not in name_list))  :
                now=datetime.now()
                dl=now.strftime("%d/%m/%Y")
                dtString=now.strftime("%H:%M:%S")
                f.writelines(f"\n{P},{i},{d},{dtString},{dl},Present")
                    
        
        #=====================face recognition=====================
    def face_recog(self):
        def draw_boundry(img,classifier,scaleFactor,minNeighbours,color,text,clf):
            if img is None or img.size==0:
                return []
             
            gray_image=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
            features=classifier.detectMultiScale(gray_image,scaleFactor,minNeighbours)
                
            coord=[]
                
            for (x,y,w,h) in features:
                cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),3)
                id,predict=clf.predict(gray_image[y:y+h,x:x+w])
                confidence=int((100*(1-predict/300)))
                    
                conn=mysql.connector.connect(host="localhost",user="root",password="karthik123",database="face_recognition")
                my_cursor=conn.cursor()
                    
                my_cursor.execute("select Name from student where StudentID=%s",(id,))
                i=my_cursor.fetchone()
                i="+".join(i) if i else "Karthik"
                print(i)
                    
                my_cursor.execute("select StudentID from student where StudentID=%s",(id,))
                P=my_cursor.fetchone()
                P="+".join(P) if P else "22027-cs-028"
                print(P)
                    
                my_cursor.execute("select department from student where StudentID=%s",(id,))
                d=my_cursor.fetchone()
                d="+".join(d) if d else "CSE"
                print(d)
                
                conn.close()
                    
                if confidence>77:
                        
                    cv2.putText(img,f"StudentID:{P}",(x,y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img,f"Name:{i}",(x,y-30),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img,f"department:{d}",(x,y-5),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    self.mark_attendance(P,i,d)
                else:
                    cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),3)
                    cv2.putText(img,"Unknown Face",(x,y-5),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                        
                coord=[x,y,w,h]
            return coord
            
           
            
            
        def recognize(img,clf,faceCascade):
            if img is None or img.size==0:
                print("Empty image received for recognition.")
                return img
            coord=draw_boundry(img,faceCascade,1.1,10,(255,255,255),"Face",clf)
            return img
            
        faceCascade=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")      
        clf=cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")
         
            
        video_cap=cv2.VideoCapture(0)
            
        while True:
            ret,img=video_cap.read()
            if not ret or img is None or img.size==0:
                print("Failed to capture image from camera.")
                break
            img=recognize(img,clf,faceCascade)
            cv2.imshow("Welcome To face Recognition",img)
                
            if cv2.waitKey(1)==13:
                break
        video_cap.release()
        cv2.destroyAllWindows()    
                        
        
        
        
        
if  __name__ == "__main__":
    
    root=Tk()
    obj=Face_Recognition(root)
    root.mainloop()