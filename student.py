from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql
import cv2
import mysql.connector


class Student:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("face Recognition System")
        
        
        
        #===========================variable================================
        self.var_dep=StringVar()
        self.var_year=StringVar()
        self.var_sem=StringVar()
        self.var_pin=StringVar()
        self.var_name=StringVar()
        self.var_Gend=StringVar()
        self.var_dob=StringVar()
        self.var_email=StringVar()
        self.var_phonenumber=StringVar()
        #self.var_photo=StringVar()
        self.var_radio1=StringVar()
        
        
        
        
        
        #first image
        img=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/cccc.jpeg")
        img=img.resize((500,100))
        self.photoimg=ImageTk.PhotoImage(img)
        
        f_lbl=Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0,width=500,height=100)
        
        
        #second image
        img1=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/eeee.jpeg")
        img1=img1.resize((500,100))
        self.photoimg1=ImageTk.PhotoImage(img1)
        
        f_lbl=Label(self.root,image=self.photoimg1)
        f_lbl.place(x=500,y=0,width=500,height=100)
        
        
        #third image
        img2=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/bbbbbb.jpeg")
        img2=img2.resize((500,100))
        self.photoimg2=ImageTk.PhotoImage(img2)
        
        f_lbl=Label(self.root,image=self.photoimg2)
        f_lbl.place(x=1000,y=0,width=500,height=100)
        
        #bg image
        img3=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/LightBlue.png")
        img3=img3.resize((1530,710))
        self.photoimg3=ImageTk.PhotoImage(img3)
        
        
        bg_img=Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=130,width=1530,height=810)
        
        
        title_lbl=Label(bg_img,text="STUDENT MANAGEMENT SYSTEM                             ",font=("times new roman",30,"bold"),bg="white",fg="black")
        title_lbl.place(x=0,y=0,width=1530,height=45)
        
        main_frame=Frame(bg_img,bd=2)
        main_frame.place(x=0,y=40,width=1480,height=600)
        
        #left panel frame
        Left_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Info",font=("times new roman",12,"bold"))
        Left_frame.place(x=20,y=0,width=600,height=480)
        
        img_left=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/ffff.jpeg")
        img_left=img_left.resize((500,130))
        self.photoimg_left=ImageTk.PhotoImage(img_left)
        
        f_lbl=Label(Left_frame,image=self.photoimg_left)
        f_lbl.place(x=40,y=0,width=500,height=130)
        
        #current course
        
        current_course_frame=LabelFrame(Left_frame,bd=2,bg="white",relief=RIDGE,text="course Info",font=("times new roman",12,"bold"))
        current_course_frame.place(x=0,y=100,width=596,height=115)
        
        
        #Department
        dep_label=Label(current_course_frame,text="Department",font=("times new roman",12,"bold"),bg="white")
        dep_label.grid(row=0,column=0,padx=10)
        
        dep_combo=ttk.Combobox(current_course_frame,textvariable=self.var_dep,font=("times new roman",12,"bold"),width=17,state="readonly")
        dep_combo["values"]=("select Department","CSE","EEE","CIVIL","MECH")
        dep_combo.current(0)
        dep_combo.grid(row=0,column=1,padx=2,pady=10,sticky=W)
        
        #Scheme
        
        scheme_label=Label(current_course_frame,text="Scheme",font=("times new roman",12,"bold"),bg="white")
        scheme_label.grid(row=0,column=2,padx=10)
        
        scheme_combo=ttk.Combobox(current_course_frame,font=("times new roman",12,"bold"),width=17,state="readonly")
        scheme_combo["values"]=("select Scheme","C-18","C-21","C-24")
        scheme_combo.current(0)
        scheme_combo.grid(row=0,column=6,padx=2,pady=10,sticky=W)
        
        
        #Year
        
        year_label=Label(current_course_frame,text="Year",font=("times new roman",12,"bold"),bg="white")
        year_label.grid(row=1,column=0,padx=10,sticky=W)
        
        year_label_combo=ttk.Combobox(current_course_frame,textvariable=self.var_year,font=("times new roman",12,"bold"),width=17,state="readonly")
        year_label_combo["values"]=("select year","2021-22","2022-23","2023-24","2024-25")
        year_label_combo.current(0)
        year_label_combo.grid(row=1,column=1,padx=2,pady=10,sticky=W)
        
        # Semester
        
        semester_label=Label(current_course_frame,text="Semester",font=("times new roman",12,"bold"),bg="white")
        semester_label.grid(row=1,column=2,padx=10,sticky=W)
        
        semester_label_combo=ttk.Combobox(current_course_frame,textvariable=self.var_sem,font=("times new roman",12,"bold"),width=17,state="readonly")
        semester_label_combo["values"]=("select Semester","I Semester","II Semester","III Semester","IV Semester","V Semester")
        semester_label_combo.current(0)
        semester_label_combo.grid(row=1,column=6,padx=2,pady=10,sticky=W)
        
        
        #class student information
        
        Class_Student_frame=LabelFrame(Left_frame,bd=2,bg="white",relief=RIDGE,text="class student info",font=("times new roman",12,"bold"))
        Class_Student_frame.place(x=0,y=230,width=596,height=300)
        
        StudentId_label=Label(Class_Student_frame,text="PIN :",font=("times new roman",12,"bold"),bg="white")
        StudentId_label.grid(row=0,column=0,padx=10,sticky=W)
        
        StudentId_label_combo=ttk.Entry(Class_Student_frame,textvariable=self.var_pin,width=20,font=("times new roman",12,"bold"))
         
        StudentId_label_combo.grid(row=0,column=1,padx=10,sticky=W)
        
        #student name
        
        StudentName_label=Label(Class_Student_frame ,text="NAME:",font=("times new roman",12,"bold"),bg="white")
        StudentName_label.grid(row=0,column=3,padx=10,sticky=W)
        
        StudentName_label_combo=ttk.Entry(Class_Student_frame,textvariable=self.var_name,width=20,font=("times new roman",12,"bold"))
         
        StudentName_label_combo.grid(row=0,column=4,padx=10,sticky=W)
        
        #gender
        
        gender_label=Label(Class_Student_frame,text="Gender",font=("times new roman",12,"bold"),bg="white")
        gender_label.grid(row=1,column=0,padx=10,sticky=W)
        
        gender_label_combo=ttk.Combobox(Class_Student_frame,textvariable=self.var_Gend,font=("times new roman",12,"bold"),width=17)
        gender_label_combo["values"]=("select Gender","Male","Female","Other")
        gender_label_combo.current(0)
        gender_label_combo.grid(row=1,column=1,padx=10,pady=10,sticky=W)
        
        #gmail
        
        mail_label=Label(Class_Student_frame,text="gmail",font=("times new roman",12,"bold"),bg="white")
        mail_label.grid(row=2,column=3,padx=10,sticky=W)
        
        mail_label_combo=ttk.Entry(Class_Student_frame,textvariable=self.var_email,width=20,font=("times new roman",12,"bold"))
         
        mail_label_combo.grid(row=2,column=4,padx=10,sticky=W)
        
        
        #phone number
        
        Ph_label=Label(Class_Student_frame,text="Phone Number",font=("times new roman",12,"bold"),bg="white")
        Ph_label.grid(row=2,column=0,padx=10,sticky=W)
        
        Ph_label_combo=ttk.Entry(Class_Student_frame,textvariable=self.var_phonenumber,width=20,font=("times new roman",12,"bold"))
         
        Ph_label_combo.grid(row=2,column=1,padx=10,sticky=W)
        
        
        
        #DOB
        
        dob_label=Label(Class_Student_frame ,text="DOB",font=("times new roman",12,"bold"),bg="white")
        dob_label.grid(row=1,column=3,padx=10,sticky=W)
        
        dob_combo=ttk.Entry(Class_Student_frame,textvariable=self.var_dob,width=20,font=("times new roman",12,"bold"))
         
        dob_combo.grid(row=1,column=4,padx=10,sticky=W)
        
        #radio button
        self.var_radio1=StringVar()
        radiobtn1=ttk.Radiobutton(Class_Student_frame,text="Take Photo",value="Yes")
        radiobtn1.grid(row=4,column=0)
        
        self.var_radio2=StringVar()
        radiobtn2=ttk.Radiobutton(Class_Student_frame,text="No Photo",value="No")
        radiobtn2.grid(row=4,column=1)
        
        #buttons frame
        
        btn_frame=Frame(Class_Student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=120,width=592,height=35)
        
        save_btn=Button(btn_frame,text="Save",command=self.add_data,width=16,font=("times new roman",12,"bold"),bg="blue",fg="white")
        save_btn.grid(row=0,column=0)
        
        update_btn=Button(btn_frame,text="Update",width=16,command=self.update_data,font=("times new roman",12,"bold"),bg="blue",fg="white")
        update_btn.grid(row=0,column=1)
        
        delete_btn=Button(btn_frame,text="Delete",width=16,command=self.delete_data,font=("times new roman",12,"bold"),bg="blue",fg="white")
        delete_btn.grid(row=0,column=2)
        
        
        reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=16,font=("times new roman",12,"bold"),bg="blue",fg="white")
        reset_btn.grid(row=0,column=3)
        
        btn_frame1=Frame(Class_Student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame1.place(x=0,y=155,width=592,height=35)
        
        take_photo=Button(btn_frame1,command=self.generate_dataset,text="TakePhoto Sample",width=32,font=("times new roman",12,"bold"),bg="blue",fg="white")
        take_photo.grid(row=1,column=0)
        
        update_photo=Button(btn_frame1,text="UpdatePhoto Sample",width=32,font=("times new roman",12,"bold"),bg="blue",fg="white")
        update_photo.grid(row=1,column=3)
        
        
        
        
        
        #Right panel
        Right_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Info",font=("times new roman",12,"bold"))
        Right_frame.place(x=625,y=0,width=630,height=460)
        
        img_Right=Image.open(r"C:\Users\karth\OneDrive\Desktop\PROJECT 2\Images/gggggg.jpeg")
        img_Right=img_Right.resize((500,130))
        self.photoimg_Right=ImageTk.PhotoImage(img_Right)
        
        f_lbl=Label(Right_frame,image=self.photoimg_Right)
        f_lbl.place(x=60,y=0,width=500,height=100)
        
        #====================search system=====================
        
        search_frame=LabelFrame(Right_frame,bd=2,bg="white",relief=RIDGE,text="Search System",font=("times new roman",12,"bold"))
        search_frame.place(x=0,y=100,width=625,height=70)
        
        search_label=Label(search_frame,text="Search By:",font=("times new roman",15,"bold"),bg="red",fg="white")
        search_label.grid(row=0,column=0,padx=10,sticky=W)
        
        search_label_combo=ttk.Combobox(search_frame,font=("times new roman",12,"bold"),width=17,state="readonly")
        search_label_combo["values"]=("select","StudentId","NAME","Phone_Number")
        search_label_combo.current(0)
        search_label_combo.grid(row=0,column=1,padx=2,pady=10,sticky=W)
        
        
        search_btn=Button(search_frame,text="Search",width=9,font=("times new roman",12,"bold"),bg="blue",fg="white")
        search_btn.grid(row=0,column=3,padx=4)
        
        
        showAll_btn=Button(search_frame,text="Show All",width=9,font=("times new roman",12,"bold"),bg="blue",fg="white")
        showAll_btn.grid(row=0,column=4,padx=4)
        
        search_entry=ttk.Entry(search_frame,text="search",width=14,font=("times new roman",12,"bold"))
        search_entry.grid(row=0,column=2,padx=10,sticky=W)
        
        #==========================table frame ================================
        table_frame=Frame(Right_frame,bd=2,bg="white",relief=RIDGE)
        table_frame.place(x=0,y=170,width=625,height=250)
        
        
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)
         
        self.student_table=ttk.Treeview(table_frame,column=("dep","year","sem","pin","name","Gend","dob","email","phonenumber","photo"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        
        
        scroll_x.pack(side=BOTTOM,fill=X)
        
        scroll_y.pack(side=RIGHT,fill=Y)
        
       
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)
        
        self.student_table.heading("dep",text="Department")
        self.student_table.heading("year",text="Year")
        self.student_table.heading("sem",text="Semester")
        self.student_table.heading("pin",text="StudentID")
        self.student_table.heading("name",text="NAME")
        self.student_table.heading("Gend",text="Gender")
        self.student_table.heading("dob",text="DOB")
        self.student_table.heading("email",text="EMAIL")
        self.student_table.heading("phonenumber",text="Phone_Number")
        self.student_table.heading("photo",text="PhotoSampleStatus")
        self.student_table["show"]="headings"
       # self.student_table.pack(fill=BOTH,expand=1)
        
        
        self.student_table.column("dep",width=100)
        self.student_table.column("year",width=100 )
        self.student_table.column("sem",width=100 )
        self.student_table.column("pin",width=100 )
        self.student_table.column("name",width=100 )
        self.student_table.column("Gend",width=100 )
        self.student_table.column("dob",width=100 )
        self.student_table.column("email",width=100)
        self.student_table.column("phonenumber",width=100 )
        self.student_table.column("photo",width=110)
        
        self.student_table.pack(fill=BOTH,expand=1)
        self.student_table.bind("<ButtonRelease>",self.get_cursor)
        self.fetch_data()
        
        
        
        
        
        #===================================function declaration===============================
        #================================ insert data ========================================
        
    def add_data(self):
        if self.var_dep.get()=="Select Department" or self.var_name.get()=="" or self.var_pin.get()=="":
            messagebox.showerror("Error","All Fields are required",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host="localhost",user="root",password="karthik123",database="face_recognition")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(    
                                                                                                  
                                                                                                self.var_dep.get(),
                                                                                                self.var_year.get(),
                                                                                                self.var_sem.get(),
                                                                                                self.var_pin.get(),
                                                                                                self.var_name.get(),
                                                                                                self.var_Gend.get(),
                                                                                                self.var_dob.get(),
                                                                                                self.var_email.get(),
                                                                                                self.var_phonenumber.get(),
                                                                                                
                                                                                                self.var_radio1.get()
                                                                                                
                                                                                             ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Student details has been added Successfully",parent=self.root)
                 
             
            except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)
                
    #============================fetch data ===============================================
    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",user="root",password="karthik123",database="face_recognition")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from student")
        data=my_cursor.fetchall()
        
        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("",END,values=i)
            conn.commit()
        conn.close()
        
    #===========================get cursor=============================
    
    def get_cursor(self,event=""):
        cursor_focus=self.student_table.focus()
        content=self.student_table.item(cursor_focus)
        data=content["values"]
        
        self.var_dep.set(data[0]),
        self.var_year.set(data[1]),
        self.var_sem.set(data[2]),
        self.var_pin.set (data[3]),
        self.var_name.set(data[4]),
        self.var_Gend.set(data[5]),
        self.var_dob.set(data[6]),
        self.var_email.set(data[7]),
        self.var_phonenumber.set(data[8]),
        
        self.var_radio1.set(data[9])
#==========update function=============
    def update_data(self):
        # Validate required fields
        if self.var_dep.get() == "select department" or self.var_pin.get() == "":
            messagebox.showerror("Error", "All fields are required", parent=self.root)
             
        else:
            try:
                Update=messagebox.askyesno("Update","Do you want to update this student details",parent=self.root)
                if Update>0:
                    conn=mysql.connector.connect(host="localhost",user="root",password="karthik123",database="face_recognition")
                    my_cursor=conn.cursor()
                    my_cursor.execute("update student set department=%s,Year=%s,Semester=%s,Name=%s,Gender=%s,dob=%s,Email=%s,Phone_Number=%s,PhotoSample=%s where StudentID=%s",(
                                                                                                                                        self.var_dep.get(),
                                                                                                                                        self.var_year.get(),
                                                                                                                                        self.var_sem.get(),
                                                                                                                                        self.var_name.get(),
                                                                                                                                        self.var_Gend.get(),
                                                                                                                                        self.var_dob.get(),
                                                                                                                                        self.var_email.get(),
                                                                                                                                        self.var_phonenumber.get(),
                                                                                                                                        
                                                                                                                                        
                                                                                                                                        self.var_radio1.get(),
                                                                                                                                        self.var_pin.get()                              
                                                                                                                                    ))
                else:
                    if not Update:
                        return
                messagebox.showinfo("Success","Student details successfully Updated",parent=self.root)
                conn.commit()
                self.fetch_data()
                conn.close()
            except Exception as es:
                messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)
                
                    
                    
            
            
             
# delete function
    def delete_data(self):
        if self.var_pin.get()=="":
            messagebox.showerror("Error","Student PIN must required",parent=self.root)
        else:
            try:
                delete=messagebox.askyesno("Student Delete Page","Do You want to delete this student",parent=self.root)
                if delete>0:
                    conn=mysql.connector.connect(host="localhost",user="root",password="karthik123",database="face_recognition")
                    my_cursor=conn.cursor()
                    sql="delete from student where StudentID=%s"
                    val=(self.var_pin.get(),)
                    my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return
                
                conn.commit()
                self.fetch_data()
                conn.close()   
                messagebox.showinfo("Delete","Successfully deleted student details",parent=self.root)
                
            except Exception as es:
               
               messagebox.showerror("Error",f"Due to:{str(es)}",parent=self.root)
                                                                                                                                                                                                         
                                                                                            
                                                                                                                          
                            
                    
                
#reset

    def reset_data(self):
        self.var_dep.set("Select Department"),
        self.var_year.set("Select Year"),
        self.var_sem.set("Select Semester"),
        self.var_pin.set(""),
        self.var_name.set(""),
        self.var_Gend.set("Select Gender"),
        self.var_dob.set(""),
        self.var_email.set(""),
        self.var_phonenumber.set(""),
        self.var_radio1.set("")
        
#====================Generate DataSet or Take Photo Sample=======================
    def generate_dataset(self):
        if self.var_dep.get()=="Select Department" or self.var_name.get()=="" or self.var_pin.get()=="":
            messagebox.showerror("Error","All Fields are required",parent=self.root)
        
        else:
            try:
                 
                conn=mysql.connector.connect(host="localhost",user="root",password="karthik123",database="face_recognition")
                my_cursor=conn.cursor()
                my_cursor.execute("select * from student")
                myresult=my_cursor.fetchall()
                id=0
                for x in myresult:
                    id+=1
                try:
                    my_cursor.execute("START TRANSACTION")
                    my_cursor.execute("update student set department=%s,Year=%s,Semester=%s,Name=%s,Gender=%s,dob=%s,Email=%s,Phone_Number=%s,PhotoSample=%s where StudentID=%s",(
                                                                                                                                        self.var_dep.get(),
                                                                                                                                        self.var_year.get(),
                                                                                                                                        self.var_sem.get(),
                                                                                                                                        self.var_name.get(),
                                                                                                                                        self.var_Gend.get(),
                                                                                                                                        self.var_dob.get(),
                                                                                                                                        self.var_email.get(),
                                                                                                                                        self.var_phonenumber.get(),
                                                                                                                                        
                                                                                                                                        
                                                                                                                                        self.var_radio1.get(),
                                                                                                                                        self.var_pin.get()                              
                                                                                                                                    ))
                
                    my_cursor.execute("COMMIT")
                    my_cursor.execute("SELECT ROW_COUNT()")
                    row_count = my_cursor.fetchone()[0]
                    if row_count == 0:
                                
                        print("No rows updated.")
                    else:
                        print("Rows updated:", row_count)
                except Exception as e:
                    
                        
                    my_cursor.execute("ROLLBACK")
                    print("Error:", e)
                conn.commit()
                self.fetch_data()
                self.reset_data()
                conn.close()
    #======================Load predefined data on face frontal from openCV================
                face_classifier=cv2.CascadeClassifier(r"C:\Users\karth\AppData\Local\Programs\Python\Python312\Lib\site-packages\cv2\data/haarcascade_frontalface_default.xml")
                def face_cropped(img):
                    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
                    faces=face_classifier.detectMultiScale(gray,1.3,5)
                    #scaling factor=1.3
                    #Minimum Neighbour=5
                    
                    for (x,y,w,h) in faces:
                        face_cropped=img[y:y+h,x:x+w]
                        return face_cropped
                    
                cap=cv2.VideoCapture(0)
                img_id=0
                while True:
                    ret,my_frame=cap.read()
                    if face_cropped(my_frame) is not None:
                        img_id+=1
                    face=cv2.resize(face_cropped(my_frame),(450,450))
                    face=cv2.cvtColor(face,cv2.COLOR_BGR2GRAY)
                    file_name_path="data/user."+str(id)+"."+str(img_id)+".jpg"
                    cv2.imwrite(file_name_path,face)
                    cv2.putText(face,str(img_id),(50,50),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),2)
                    cv2.imshow("Cropped Face",face)
                    
                    if cv2.waitKey(1)==13 or int(img_id)==100:
                        break
                    
                cap.release()
                cv2.destroyAllWindows()
                messagebox.showinfo("Result","Generating data sets completed!!!")
            
            
            
            except Exception as es:
               
               messagebox.showerror("Error",f"Due to:{str(es)}",parent=self.root)     
                    
        
        
        
        







if  __name__ == "__main__":
    
    root=Tk()
    obj=Student(root)
    root.mainloop()