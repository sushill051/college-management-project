
from tkinter import *
from tkinter import messagebox
from tkinter import PhotoImage
import sqlite3
from tkinter import *
from tkinter import PhotoImage
from tkinter.ttk import Combobox
from datetime import datetime
import random
from tkcalendar import DateEntry
from fpdf import FPDF



window = Tk()
window.title("Sign Up")
window.geometry('925x500+300+200')
window.configure(bg='#dfdcf1')
window.resizable(False,False)
reg_no=0

connection=sqlite3.connect('student_reg.db')
cursor=connection.cursor()


image_bck=PhotoImage(file='9334.png')
Label(window,image=image_bck,border=0,bg='#dfdcf1').place(x=0,y=0)

t=Label(window,text='project by sushil kumar') 
t.config(font=("courier",19),bg='#dfdcf1')
t.place(x=529,y=0)

frame=Frame(window,width=350,height=430,bg='#a69fcb')
frame.place(x=530,y=35)
def signup_reg():
        frame=Frame(window,width=350,height=430,bg='#a69fcb')
        frame.place(x=530,y=35)
        
        heading=Label(frame,text="Sign Up",fg='white',bg='#a69fcb',font=('bold italic',20,'bold'))
        heading.place(x=130,y=15)

        def on_enter(a):
            username.delete(0,'end')
        def on_leave(a):
            if username.get()=='':
                username.insert(0,'Username')

        username=Entry(frame,width=25,fg='white',border=0,bg='#a69fcb',font=('bold italic',11,'bold'))
        username.place(x=40,y=100)
        username.insert(0,'Username')
        username.bind("<FocusIn>",on_enter)
        username.bind("<FocusOut>",on_leave)


        Frame(frame,width=260,height=2,bg='black').place(x=40,y=125)


        def on_enter(a):
            password.delete(0,'end')
            password.config(show='')
        def on_leave(a):
            if password.get()=='':
                password.insert(0,'Password')
            else:
                password.config(show='*')
        
        

        password=Entry(frame,width=25,fg='white',border=0,bg='#a69fcb',font=('bold italic',11,'bold'))
        password.place(x=40,y=155)
        password.insert(0,'Password')
        password.bind("<FocusIn>",on_enter)
        password.bind("<FocusOut>",on_leave)

        

        Frame(frame,width=260,height=2,bg='black').place(x=40,y=180)


        def on_enter(e):
            cnf_password.delete(0,'end')
            cnf_password.config(show='')
            
        def on_leave(e):
            if cnf_password.get()=='':
                cnf_password.insert(0,'Confirm Password')
            else:
                cnf_password.config(show='*')
    
        cnf_password=Entry(frame,width=25,fg='white',border=0,bg='#a69fcb',font=('bold italic',11,'bold'))
        cnf_password.place(x=40,y=210)
        cnf_password.insert(0,'Confirm Password')
        cnf_password.bind("<FocusIn>",on_enter)
        cnf_password.bind("<FocusOut>",on_leave)

        Frame(frame,width=260,height=2,bg='black').place(x=40,y=235)

        def signup():
            user=username.get()
            passw=password.get()
            cnf_pass=cnf_password.get()
            cursor.execute("create table if not exists stu_data(username varchar(10),password varchar(10))")
            data=cursor.execute("select * from stu_data where username='"+user+"'")
            try:
             data=cursor.fetchone()[0]
            except:
                print("registered")
            
            if data==user:
                messagebox.showinfo('username','Username already Exits')
            elif passw==cnf_pass:
                cursor.execute("insert into stu_data values('"+user+"','"+passw+"')")
                connection.commit()
                messagebox.showinfo('signup','Signup Succesful')
                signin_again()
            else:
                messagebox.showinfo('Password check','Password did not match')


            
        signup_Button=Button(frame, text="Sign Up",fg='white',bg="#7b68e1",justify="center",bd=5,font=("bold italic", 12,'bold'),width=25,padx=2,command=signup)
        signup_Button.place(x=45,y=290)
        

        label=Label(frame,text="do you have already account ?",bg='#a69fcb').place(x=60,y=340)

        login_button=Button(frame, text="SignIn",justify="center",font=("bold italic", 10,'bold'),border=0,bg='#a69fcb',fg="#3111db",command=signin_again).place(x=230,y=335)



def signin_again():
    frame.destroy()
    frame2=Frame(window,width=350,height=430,bg='#a69fcb')
    frame2.place(x=530,y=35)

    heading2=Label(frame2,text="Sign In",fg='white',bg='#a69fcb',font=('bold italic',20,'bold'))
    heading2.place(x=130,y=15)

    def on_enter(a):
        log_username.delete(0,'end')
    def on_leave(a):
        if log_username.get()=='':
            log_username.insert(0,'Username')

    log_username=Entry(frame2,width=25,fg='white',border=0,bg='#a69fcb',font=('bold italic',11,'bold'))
    log_username.place(x=40,y=125)
    log_username.insert(0,'Username')
    log_username.bind("<FocusIn>",on_enter)
    log_username.bind("<FocusOut>",on_leave)
    Frame(frame2,width=260,height=2,bg='black').place(x=40,y=150)

    def on_enter(a):
        log_password.delete(0,'end')
        log_password.config(show='*')
    def on_leave(a):
        if log_password.get()=='':
            log_password.insert(0,'Password')
        else:
            log_password.config(show='*')

    log_password=Entry(frame2,width=25,fg='white',border=0,bg='#a69fcb',font=('bold italic',11,'bold'))
    log_password.place(x=40,y=185)
    log_password.insert(0,'Password')
    log_password.bind("<FocusIn>",on_enter)
    log_password.bind("<FocusOut>",on_leave)
    Frame(frame2,width=260,height=2,bg='black').place(x=40,y=210)

    def signin():
            user=log_username.get()
            passw=log_password.get()
           
            data=cursor.execute("select username,password from stu_data where username='"+user+"'")
            data=cursor.fetchmany()
            for row in data:
                if row[0]==user and row[1]==passw:
                    messagebox.showinfo('signin','Signin Successful')
                    window.destroy()
                    main()
                    
                else:
                    messagebox.showinfo('Signin','Invalid User or Password')

           

    signin_Button=Button(frame2, text="Sign In",fg='white',bg="#7b68e1",justify="center",bd=3,font=("bold italic", 12,'bold'),width=25,padx=2,command=signin)
    signin_Button.place(x=45,y=290)
    Label(frame2,text="I don't have account ?",bg='#a69fcb').place(x=70,y=340)

    log_Button=Button(frame2, text="Sign Up",justify="center",font=("bold italic", 10,'bold'),border=0,bg='#a69fcb',fg="#3111db",command=signup_reg).place(x=210,y=335)



def main():
    
    window4=Tk()
    window4.title("Student Registration form")
    window4.geometry('1280x720+150+80')
    window4.configure(bg="#6bc9e8")
    window4.resizable(False,False)
    
    
    M_frame=Frame(window4,width=1230,height=130,bg="#faf8e6")
    M_frame.place(x=25,y=30)

    image_bck=PhotoImage(file='ctlogo.png')
    Label(M_frame,image=image_bck,border=0,bg="#faf8e6").place(x=500,y=20)
    Label(M_frame,text="www.Ctinstitute.com",bg="#faf8e6",fg='black',font=('bold italic',10,'bold')).place(x=1000,y=60)
    Label(M_frame,text="Email:sushilr051@gmail.com",bg="#faf8e6",fg='black',font=('bold italic',8,'bold')).place(x=1000,y=80)
    Label(M_frame,text="Phone No:93345-56979",bg="#faf8e6",fg='black',font=('bold italic',8,'bold')).place(x=1000,y=100)


    M_frame2=Frame(window4,width=1230,height=510,bg="#faf8e6")
    M_frame2.place(x=25,y=180)

    
    def student_reg():
        window4.destroy()
        window2=Tk()
        window2.title("Student Registration form")
        window2.geometry('1280x720+150+80')
        window2.configure(bg="#6bc9e8")
        window2.resizable(False,False)
        connection=sqlite3.connect("student_reg.db")
        curser=connection.cursor()

        R_frame=Frame(window2,width=1230,height=130,bg="#faf8e6")
        R_frame.place(x=25,y=30)

        image_bck=PhotoImage(file='ctlogo.png')
        Label(R_frame,image=image_bck,border=0,bg="#faf8e6").place(x=500,y=20)
        Label(R_frame,text="www.Ctinstitute.com",bg="#faf8e6",fg='black',font=('bold italic',10,'bold')).place(x=1000,y=60)
        Label(R_frame,text="Email:sushilr051@gmail.com",bg="#faf8e6",fg='black',font=('bold italic',8,'bold')).place(x=1000,y=80)
        Label(R_frame,text="Phone No:93345-56979",bg="#faf8e6",fg='black',font=('bold italic',8,'bold')).place(x=1000,y=100)


        R_frame2=Frame(window2,width=1230,height=510,bg="#faf8e6")
        R_frame2.place(x=25,y=180)

        Label(R_frame2,text='(SENIOR COLLEGE / SELF-FINANCED COURSES)',bg="#faf8e6",fg='black',font=('bold italic',11,'bold')).place(x=440,y=5)
        m_frame=Frame(R_frame2,width=1180,height=50,bg="#d0ecf5").place(x=25,y=40)
        Label(R_frame2,text='Official Information',bg="#d0ecf5",fg='black',font=('bold italic',11,'bold')).place(x=540,y=50)


        Label(R_frame2,text='Session:*',fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=100,y=120)
        combo1 =Combobox(R_frame2, values=["2024-2025", "2025-2026", "2026-2027", "2028-2029", "2030-2031"],width=40,background="#d0ecf5",font=('bold italic',9,'bold'))
        combo1.set('2024-2025')
        combo1.place(x=190,y=122)

        colleges_in_jalandhar = [
            "Select college",
            "CT group of institute",
            "Guru Nanak Dev Engineering College",
            "Polytechnic College Jalandhar",
            "Indira Gandhi National Open University (IGNOU) Regional Centre",
            "Panjab University Regional Centre",
            "Lyallpur Khalsa College",
            "Hindu College",
            "Satyam College of Engineering & Technology",
            "Kanya Maha Vidyalaya",
            "Mohan Lal Sukhadia University",
            "Sardar Bhagwan Singh Post Graduate Institute of Biomedical Sciences & Research"
        ]

        Label(R_frame2,text='College:*',fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=100,y=180)
        combo2 =Combobox(R_frame2, values=colleges_in_jalandhar,width=40,background="#d0ecf5",font=('bold italic',10,'bold'))
        combo2.set('Select college')
        combo2.place(x=190,y=182)


        current_date=datetime.now().date()
        formatted_date = current_date.strftime("%d-%m-%Y")
        Label(R_frame2,text=' Date:*',fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=100,y=240)
        combo3 =Combobox(R_frame2,width=40,background="#d0ecf5",font=('bold italic',10,'bold'))
        combo3.config(state="readonly")
        combo3.set(formatted_date)
        combo3.place(x=190,y=242)


        courses = [
            "Select course",
            "Bachelor of Technology (B.Tech)",
            "Master of Technology (M.Tech)",
            "Bachelor of Science (B.Sc)",
            "Master of Science (M.Sc)",
            "Bachelor of Arts (B.A)",
            "Master of Arts (M.A)",
            "Bachelor of Commerce (B.Com)",
            "Master of Commerce (M.Com)",
            "Diploma in Engineering",
            "Postgraduate Diploma in Management (PGDM)",
            "Bachelor of Business Administration (BBA)",
            "Master of Business Administration (MBA)",
            "Bachelor of Computer Applications (BCA)",
            "Master of Computer Applications (MCA)",
            "Nursing Programs",
            "Pharmacy Programs"
        ]
        Label(R_frame2,text='Course:*',fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=690,y=120)
        combo4 =Combobox(R_frame2,values=courses,width=40,background="#d0ecf5",font=('bold italic',10,'bold'))
        combo4.set("Select course")
        combo4.place(x=780,y=120)



        btech_branches = [
            "Select Branch",
            "Computer Science and Engineering",
            "Information Technology",
            "Electronics and Communication Engineering",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering",
            "Biotechnology",
            "Aerospace Engineering",
            "Automobile Engineering",
            "Production Engineering",
            "Mining Engineering",
            "Environmental Engineering",
            "Petroleum Engineering",
            "Structural Engineering"
        ]

        Label(R_frame2,text='Branch:*',fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=690,y=180)
        combo5 =Combobox(R_frame2,values=btech_branches,width=40,background="#d0ecf5",font=('bold italic',10,'bold'))
        combo5.set("Select Branch")
        combo5.place(x=780,y=180)



        Label(R_frame2,text=' Fee:',fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=690,y=240)
        combo6 =Combobox(R_frame2,width=40,background="#d0ecf5",font=('bold italic',10,'bold'))
        combo6.config(state="readonly")
        combo6.set("500")
        combo6.place(x=780,y=240)

        txt="  IMPORTANT :- PLEASE NOTE ALL APPLICATION TO BE DONE THROUGH ONLINE PROCESS ONLY. FORMS MUST BE FILLED CORRECTLY. BE CAREFULL \n\nWHILE FILLING THE FORM.ANY MISTAKE HELD IN THE FORM COLLEGE WILL NOT BE RESPONSIBLE FOR THE SAME."
        Label(R_frame2,text=txt,fg='black',bg="#faf8e6",font=('Times New Roman',11)).place(x=80,y=300)

        txt2="NOTE : IF YOU WANT TO APPLY FOR MORE THAN ONE COURSE, YOU NEED TO APPLY ANOTHER FORM"
        Label(R_frame2,text=txt2,fg='black',bg="#faf8e6",font=('Times New Roman',11,'bold')).place(x=220,y=380)


        def next():
            
            global reg_no
            random_no = random.randint(10000, 99999)
            curser.execute("create table if not exists offical_data(reg_id varchar(15),session varchar(10),college varchar(100),date varchar(20),course varchar(20),branch varchar(20),fee varchar(10))")
            
            data=curser.execute("select reg_id from offical_data")
            data=curser.fetchone()
            if data!=random_no:
                reg_no=random_no
            else:
             reg_no=random.randint(1000000, 9999999)
                
            if combo1.get() !="" and combo2.get() !="" and combo2.get() !='Select college'and combo3.get() !=""and combo4.get() !=""and combo4.get() !='Select course'and combo5.get() !=""and combo5.get() !='Select Branch' and combo6.get()!="":
                curser.execute("insert into offical_data values('"+str(reg_no)+"','"+combo1.get()+"','"+combo2.get()+"','"+combo3.get()+"','"+combo4.get()+"','"+combo5.get()+"','"+combo6.get()+"')")
                connection.commit()
                R_frame2.destroy()
                nextPersnoal()
            else:
                print("invalid entry")
                messagebox.showinfo('Data entry','Please fill all Details carefully!')
            
            
        def nextPersnoal():
            R_frame3=Frame(window2,width=1230,height=510,bg="#faf8e6")
            R_frame3.place(x=25,y=180)

            Label(R_frame3,text='REGISTRATION NUMBER : '+str(reg_no),bg="#faf8e6",fg='black',font=('bold italic',11,'bold')).place(x=515,y=5)
            m_frame=Frame(R_frame3,width=1180,height=50,bg="#d0ecf5").place(x=25,y=40)
            Label(R_frame3,text='Personal  Information',bg="#d0ecf5",fg='black',font=('bold italic',11,'bold')).place(x=540,y=50)

            Label(R_frame3,text='Student Name:*',fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=90,y=120)
            entry1 =Entry(R_frame3,width=25,fg='black',border=.5,bg='white',font=('bold italic',11,'bold',))
            entry1.place(x=250,y=122)

            Label(R_frame3,text="Father's Name:*",fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=90,y=180)
            entry2 =Entry(R_frame3,width=25,fg='black',border=.5,bg='white',font=('bold italic',11,'bold',))
            entry2.place(x=250,y=182)

            Label(R_frame3,text="Mother's Name:*",fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=90,y=240)
            entry3 =Entry(R_frame3,width=25,fg='black',border=.5,bg='white',font=('bold italic',11,'bold',))
            entry3.place(x=250,y=242)

            Label(R_frame3,text="Parent's Mob. No.:*",fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=90,y=300)
            entry4 =Entry(R_frame3,width=25,fg='black',border=.5,bg='white',font=('bold italic',11,'bold',))
            entry4.place(x=250,y=302)

            Label(R_frame3,text='DOB:*',fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=750,y=120)
            entry5 =DateEntry(R_frame3, width=15, background='lightblue', foreground='white', borderwidth=2,state="readonly")
            entry5.place(x=870,y=120)
            
            Label(R_frame3,text='Gender:*',fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=748,y=180)
            gender1 =Combobox(R_frame3, values=["Male","Female","Other"],width=25,background="white",font=('bold italic',9,'bold'),state="readonly")
            gender1.set('Select Gender')
            gender1.place(x=870,y=180)
            
            Label(R_frame3,text="Mobile No.:* ",fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=748,y=240)
            entry6 =Entry(R_frame3,width=25,fg='black',border=.5,bg='white',font=('bold italic',11,'bold',))
            entry6.place(x=870,y=242)
            
            Label(R_frame3,text="Email id:*",fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=748,y=300)
            entry7 =Entry(R_frame3,width=25,fg='black',border=.5,bg='white',font=('bold italic',11,'bold',))
            entry7.place(x=870,y=302)
            

            Label(R_frame3,text="Permanent Addr:*",fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=90,y=360)
            entry8 =Entry(R_frame3,width=25,fg='black',border=.5,bg='white',font=('bold italic',11,'bold',))
            entry8.place(x=250,y=362)

            Label(R_frame3,text="Pin Code:*",fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=748,y=360)
            entry9 =Entry(R_frame3,width=25,fg='black',border=.5,bg='white',font=('bold italic',11,'bold',))
            entry9.place(x=870,y=362)

            def nextAcadmic():
                stu_name=entry1.get()
                father_name=entry2.get()
                mother_name=entry3.get()
                parent_no=entry4.get()
                dob=entry5.get()
                stu_gender=gender1.get()
                stu_mobile=entry6.get()
                stu_email=entry7.get()
                permanent_add=entry8.get()
                pin_code=entry9.get()
               

                curser.execute("create table if not exists personal_data(Reg_id varchar(15),stu_name varchar(50),father_name varchar(50),mother_name varchar(50),parent_no varchar(15),dob varchar(20),gender varchar(15),stu_mobile varchar(15),stu_email varchar(30),permanent_add varchar(100),pin_code varchar(10))")
                if stu_name!=""and father_name!="" and mother_name!="" and parent_no!="" and len(parent_no)==10 and dob!=""and stu_gender!=""and stu_gender!="Select Gender" and stu_mobile!="" and len(stu_mobile)==10 and stu_email!="" and permanent_add!="" and pin_code!="" and len(pin_code)==6:
                    curser.execute("insert into personal_data values('"+str(reg_no)+"','"+stu_name+"','"+father_name+"','"+mother_name+"','"+parent_no+"','"+dob+"','"+stu_gender+"','"+stu_mobile+"','"+stu_email+"','"+permanent_add+"','"+pin_code+"')")
                    connection.commit()
                    R_frame3.destroy()
                    nextAcadmicdata()
                else:
                    messagebox.showinfo('Data entery','Fill all details carefully!')
                    print("invalid entry")

            next_btn2=Button(R_frame3,text="NEXT >>",font=('Times New Roman',14,'bold'),bg="#faf8e6",fg='#de1e14',width=15,border=0,height=2,bd=10,command=nextAcadmic).place(x=550,y=450)
            
        def nextAcadmicdata():
            R_frame4=Frame(window2,width=1230,height=510,bg="#faf8e6")
            R_frame4.place(x=25,y=180)

            Label(R_frame4,text='REGISTRATION NUMBER : '+str(reg_no),bg="#faf8e6",fg='black',font=('bold italic',11,'bold')).place(x=515,y=5)
            m_frame=Frame(R_frame4,width=1180,height=50,bg="#d0ecf5").place(x=25,y=40)
            Label(R_frame4,text='Academic Qualification',bg="#d0ecf5",fg='black',font=('bold italic',11,'bold')).place(x=540,y=50)

            Label(R_frame4,text='Select Board type:*',fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=90,y=120)
            entrya =Combobox(R_frame4, values=["CBSE", "ICSE", "State Board", "IB", "Others"],width=25,background="#d0ecf5",font=('bold italic',10,'bold'))
            entrya.set("Select Board")
            entrya.place(x=250,y=122)

            Label(R_frame4,text="12th Roll No.*",fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=90,y=180)
            entryb =Entry(R_frame4,width=25,fg='black',border=.5,bg='white',font=('bold italic',11,'bold',))
            entryb.place(x=250,y=182)

            Label(R_frame4,text="Marks Obtained:*",fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=90,y=240)
            entryc =Entry(R_frame4,width=25,fg='black',border=.5,bg='white',font=('bold italic',11,'bold',))
            entryc.place(x=250,y=242)

            Label(R_frame4,text="% Obtained:*",fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=90,y=300)
            entryd =Entry(R_frame4,width=25,fg='black',border=.5,bg='white',font=('bold italic',11,'bold',))
            entryd.place(x=250,y=302)

            Label(R_frame4,text='Passing year:*',fg='black',bg="#faf8e6",font=('bold italic',11,'bold'),justify='left').place(x=750,y=120)
            entrye =DateEntry(R_frame4, width=15, background='lightblue', foreground='white', borderwidth=2,state="readonly")
            entrye.place(x=890,y=120)

            Label(R_frame4,text='Select Subject:*',fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=750,y=180)
            entryf =Combobox(R_frame4, values=["Science", "comm", "Arts","Others"],width=25,background="#d0ecf5",font=('bold italic',10,'bold'))
            entryf.set("Select Subject")
            entryf.place(x=890,y=182)
            
            Label(R_frame4,text="Out Of:*",fg='black',bg="#faf8e6",font=('bold italic',11,'bold')).place(x=750,y=240)
            entryg =Entry(R_frame4,width=25,fg='black',border=.5,bg='white',font=('bold italic',11,'bold',))
            entryg.place(x=890,y=242)

            Label(R_frame4,text="School Name:*",fg='black',bg="#faf8e6",font=('bold italic',11,'bold'),justify='left').place(x=750,y=300)
            entryh =Entry(R_frame4,width=25,fg='black',border=.5,bg='white',font=('bold italic',11,'bold',))
            entryh.place(x=890,y=302)
            
            def Submitbtn():
                board=entrya.get()
                roll12th=entryb.get()
                marksobtai=entryc.get()
                percentmarks=entryd.get()
                passingyr=entrye.get()
                subject=entryf.get()
                outofmarks=entryg.get()
                sclname=entryh.get()
                curser.execute("create table if not exists Acadmic_data(Reg_id varchar(15),board varchar(20),Roll_no varchar(30),marks_obtain varchar(20),percentage varchar(15),passing_year varchar(20),subject varchar(15),outof_marks varchar(15),school_name varchar(30))")
                if board!=""and board!="Select Board"and roll12th!="" and marksobtai!="" and percentmarks!="" and passingyr!="" and subject!=""and subject!="Select Subject"and outofmarks!=""and sclname!="":
                        curser.execute("insert into Acadmic_data values('"+str(reg_no)+"','"+board+"','"+roll12th+"','"+marksobtai+"','"+percentmarks+"','"+passingyr+"','"+subject+"','"+outofmarks+"','"+sclname+"')")
                        connection.commit()
                        messagebox.showinfo('Submit','Your application is successfully submitted\n'+"Your Registration Id :"+str(reg_no))
                        window2.destroy()
                        main()
                        
                    
                else:
                    print("invalid entry")

            next_btn=Button(R_frame4,text="SUBMIT",font=('Times New Roman',14,'bold'),bg="#faf8e6",fg='#de1e14',width=15,border=0,height=2,bd=10,command=Submitbtn).place(x=550,y=450)
        
        def bck_main():
            window2.destroy()
            main()

        next_btn=Button(R_frame2,text="NEXT >>",font=('Times New Roman',14,'bold'),bg="#faf8e6",fg='#de1e14',width=15,border=0,height=2,bd=10,command=next).place(x=550,y=450)
        Button(R_frame2,text="<<Back",font=('bold italic',14,'bold'),border=0,bg="#faf8e6",fg="red",width=12,bd=10,command=bck_main).place(x=1070,y=450)
        window2.mainloop()
    def getdata():
        window4.destroy()
        window3=Tk()
        window3.title("Student data")
        window3.geometry('1280x720+150+80')
        window3.configure(bg="#6bc9e8")
        window3.resizable(False,False)
        
        
        G_frame=Frame(window3,width=1230,height=130,bg="#faf8e6")
        G_frame.place(x=25,y=30)

        image_bck=PhotoImage(file='ctlogo.png')
        Label(G_frame,image=image_bck,border=0,bg="#faf8e6").place(x=500,y=20)
        Label(G_frame,text="www.Ctinstitute.com",bg="#faf8e6",fg='black',font=('bold italic',10,'bold')).place(x=1000,y=60)
        Label(G_frame,text="Email:sushilr051@gmail",bg="#faf8e6",fg='black',font=('bold italic',8,'bold')).place(x=1000,y=80)
        Label(G_frame,text="Phone No:93345-56979",bg="#faf8e6",fg='black',font=('bold italic 400',8,'bold')).place(x=1000,y=100)


        G_frame2=Frame(window3,width=1230,height=510,bg="#faf8e6")
        G_frame2.place(x=25,y=180)

        Label(G_frame2,text="Registration Id:",font=('bold italic',10,'bold'),bg="#faf8e6").place(x=40,y=30)
        st_regid=Entry(G_frame2,width=25,fg='black',border=.5,bg='white',font=('bold italic',14,'bold',))
        st_regid.place(x=180,y=30)

        Label(G_frame2,text="Student Name:",font=('bold italic',10,'bold'),bg="#faf8e6").place(x=520,y=30)
        st_name=Entry(G_frame2,width=25,fg='black',border=.5,bg='white',font=('bold italic',14,'bold',))
        st_name.place(x=660,y=30)

        def st_ddata():
            curser=connection.cursor()
            global s_rid
            s_rid=st_regid.get()
            s_name=st_name.get()

            if s_rid=="" or len(s_rid)==5:
                off_data=curser.execute("select * from offical_data where reg_id='"+s_rid+"'")
                off_data=curser.fetchall()
                global cur_rid,cur_session,cur_clg,cur_course,cur_branch,cur_fee,cur_name,cur_father,cur_mother,cur_gender,cur_dob,cur_email,cur_date
            
                #print(off_data)
                for row in off_data: 
                    
                    cur_rid=row[0]
                    cur_session=row[1]
                    cur_clg=row[2]
                    cur_date=row[3]
                    cur_course=row[4]
                    cur_branch=row[5]
                    cur_fee=row[6]
                per_data=curser.execute("select * from personal_data where reg_id='"+s_rid+"'")
                per_data=curser.fetchall()
                #print(per_data)
                for row in per_data: 
                    cur_name=row[1]
                    cur_father=row[2]
                    cur_mother=row[3]
                    cur_parno=row[4]
                    cur_dob=row[5]
                    cur_gender=row[6]
                    cur_stuno=row[7]
                    cur_email=row[8]
                    cur_paddres=row[9]
                    cur_pincode=row[10]
                acd_data=curser.execute("select * from Acadmic_data where reg_id='"+s_rid+"'")
                acd_data=curser.fetchall()
                #print(acd_data)
                for row in acd_data: 
                    cur_board=row[1]
                    cur_roll=row[2]
                    cur_marks=row[3]
                    cur_percentage=row[4]
                    cur_passingyr=row[5]
                    cur_subject=row[6]
                    cur_outofm=row[7]
                    cur_sclname=row[8]
                try:
                    if s_rid==cur_rid: 

                        Label(G_frame2,text="Registration No. :-"+cur_rid,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=40,y=130)
                        Label(G_frame2,text="Student Name. :-"+cur_name,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=40,y=160)
                        Label(G_frame2,text="Father's Name:- "+cur_father,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=40,y=190)
                        Label(G_frame2,text="Mother's Name:- "+cur_mother,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=40,y=220)
                        Label(G_frame2,text="Parent No. :-"+cur_parno,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=40,y=250)
                        Label(G_frame2,text="Date of Birth :-"+cur_dob,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=40,y=280)
                        Label(G_frame2,text="Gender:- "+cur_gender,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=40,y=310)
                        Label(G_frame2,text="Student No.:- "+cur_stuno,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=40,y=340)
                        Label(G_frame2,text="Studnet email:- "+cur_email,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=40,y=370)
                        Label(G_frame2,text="Permanent Address:- "+cur_paddres,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=40,y=400)
                        Label(G_frame2,text="Pin Code:- "+cur_pincode,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=40,y=430)
                        Label(G_frame2,text="Session:- "+cur_session,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=500,y=130)
                        Label(G_frame2,text="College Name:- "+cur_clg,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=500,y=160)
                        Label(G_frame2,text="Date of Reg:- "+cur_date,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=500,y=190)
                        Label(G_frame2,text="Course Name:- "+cur_course,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=500,y=220)
                        Label(G_frame2,text="Branch Name:- "+cur_branch,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=500,y=250)
                        Label(G_frame2,text="Fees :- "+cur_fee,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=500,y=280)
                        Label(G_frame2,text="Board Type:- "+cur_board,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=500,y=310)
                        Label(G_frame2,text="12th Roll No.:- "+cur_roll,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=500,y=340)
                        Label(G_frame2,text="12th Marks:- "+cur_marks,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=500,y=370)
                        Label(G_frame2,text="12th %:- "+cur_percentage,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=500,y=400)
                        Label(G_frame2,text="Passing year:- "+cur_passingyr,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=500,y=430)
                        Label(G_frame2,text="Subject :- "+cur_subject,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=900,y=130)
                        Label(G_frame2,text="Out of marks.:- "+cur_outofm,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=900,y=160)
                        Label(G_frame2,text="School/college Name:- "+cur_sclname,font=('bold italic',10,'bold'),bg="#faf8e6").place(x=900,y=190)
                        prin.config(command=print)

                except:
                    messagebox.showinfo('info',"Invalid Registration id")

            else:
                messagebox.showinfo('info',"Invalid Registration id")

            
        def back():
            window3.destroy()
            main()
        
        def print():
            pdf=FPDF()
            pdf.add_page()
            pdf.set_font("Times", size=18)
            pdf.write(15,"                                      Registration Recipt                  \n\n")
            pdf.set_font("Times", size=11)
            pdf.write(5,"Registration No. :-"+cur_rid+"\nStudent name:-"+cur_name+"\nFather's Name:-"+cur_father+"\nMother's Name:-" +cur_mother+"")
            
            pdf.image("print.png",x=150,y=40,w=50)
            pdf.output("student.pdf")


        image=PhotoImage(file="print.png")
        newimage=image.subsample(15,15)

        prin=Button(G_frame2,text="print",image=newimage,font=('bold italic',10,'bold'),border=0,bg="#faf8e6")
        prin.place(x=1161,y=18)
        get_databtn=Button(G_frame2,text="Get Data",font=('bold italic',10,'bold'),border=0.5,bg="#ffa857",fg="white",width=12,command=st_ddata).place(x=1050,y=25)
        Button(G_frame2,text="<<Back",font=('bold italic',10,'bold'),border=0.5,bg="#faf8e6",fg="red",width=12,bd=10,command=back).place(x=1050,y=450)
        window3.mainloop()
    def alldata():
        window4.destroy()
        window5=Tk()
        window5.title("college data")
        window5.geometry('1410x720+30+80')
        window5.configure(bg="#faf8e6")
        window5.resizable(False,False)



        connection=sqlite3.connect('student_reg.db')
        curserr=connection.cursor()



        G_frame=Frame(window5,width=1360,height=130,bg="#faf8e6")
        G_frame.place(x=25,y=30)


        G_frame2=Frame(window5,width=1230,height=510,bg="#faf8e6")
        G_frame2.place(x=25,y=180)


        image_bck=PhotoImage(file='ctlogo.png')

        Label(G_frame,image=image_bck,border=0,bg="#faf8e6").place(x=500,y=20)
        Label(G_frame,text="www.ctinstitute.com",bg="#faf8e6",fg='black',font=('bold italic',10,'bold')).place(x=1200,y=60)
        Label(G_frame,text="Email:sushilr051@gmail",bg="#faf8e6",fg='black',font=('bold italic',8,'bold')).place(x=1200,y=80)
        Label(G_frame,text="Phone No:93345-56979",bg="#faf8e6",fg='black',font=('bold italic 400',8,'bold')).place(x=1200,y=100)
        #Label(G_frame,text="CT Institute of Higher Studies",bg="#faf8e6",fg='black',font=('bold italic',40,'bold',UNDERLINE)).place(x=100,y=20)

        data=curserr.execute("select * from personal_data")
        data=curserr.fetchall()
        i=1

        for row in data:
            print(row[0])
            
            stu_reg=row[0]
            stu_name=row[1]
            stu_father=row[2]
            stu_mother=row[3]
            stu_par_no=row[4]
            stu_dob=row[5]
            stu_gender=row[6]
            stu_stuno=row[7]
            student_email=row[8]
            stu_paddres=row[9]
            stu_pincode=row[10]
            Label(G_frame2,text=stu_reg,font=('bold italic',10,'bold'),bg="#faf8e6").grid(column=0,row=i,padx=10,pady=5)
            Label(G_frame2,text=stu_name,font=('bold italic',10,'bold'),bg="#faf8e6").grid(column=1,row=i,padx=10,pady=5)
            Label(G_frame2,text=stu_father,font=('bold italic',10,'bold'),bg="#faf8e6").grid(column=2,row=i,padx=10,pady=5)
            Label(G_frame2,text=stu_mother,font=('bold italic',10,'bold'),bg="#faf8e6").grid(column=3,row=i,padx=10,pady=5)
            Label(G_frame2,text=stu_par_no,font=('bold italic',10,'bold'),bg="#faf8e6").grid(column=4,row=i,padx=10,pady=5)
            Label(G_frame2,text=stu_dob,font=('bold italic',10,'bold'),bg="#faf8e6").grid(column=5,row=i,padx=10,pady=5)
            Label(G_frame2,text=stu_gender,font=('bold italic',10,'bold'),bg="#faf8e6").grid(column=6,row=i,padx=10,pady=5)
            Label(G_frame2,text=stu_stuno,font=('bold italic',10,'bold'),bg="#faf8e6").grid(column=7,row=i,padx=10,pady=5)
            Label(G_frame2,text=student_email,font=('bold italic',10,'bold'),bg="#faf8e6").grid(column=8,row=i,padx=20,pady=5)
            Label(G_frame2,text=stu_paddres,font=('bold italic',10,'bold'),bg="#faf8e6").grid(column=9,row=i,padx=10,pady=5)
            Label(G_frame2,text=stu_pincode,font=('bold italic',10,'bold'),bg="#faf8e6").grid(column=10,row=i,padx=10,pady=5)
            i=i+1
            

        Label(G_frame2,text="Reg_Id",font=('bold italic',10,'bold'),bg="white",fg='red').grid(column=0,row=0,padx=5,pady=5)

        Label(G_frame2,text="Student Name",font=('bold italic',10,'bold'),bg="#faf8e6",fg='red').grid(column=1,row=0,padx=5,pady=5)

        Label(G_frame2,text="Father's Name ",font=('bold italic',10,'bold'),bg="#faf8e6",fg='red').grid(column=2,row=0,padx=5,pady=5)

        Label(G_frame2,text="Mother's Name: ",font=('bold italic',10,'bold'),bg="#faf8e6",fg='red').grid(column=3,row=0,padx=5,pady=5)

        Label(G_frame2,text="Parent No. ",font=('bold italic',10,'bold'),bg="#faf8e6",fg='red').grid(column=4,row=0,padx=5,pady=5)

        Label(G_frame2,text="Date of Birth ",font=('bold italic',10,'bold'),bg="#faf8e6",fg='red').grid(column=5,row=0,padx=5,pady=5)

        Label(G_frame2,text="Gender ",font=('bold italic',10,'bold'),bg="#faf8e6",fg='red').grid(column=6,row=0,padx=5,pady=5)

        Label(G_frame2,text="Student No. ",font=('bold italic',10,'bold'),bg="#faf8e6",fg='red').grid(column=7,row=0,padx=5,pady=5)

        Label(G_frame2,text="student_email ",font=('bold italic',10,'bold'),bg="#faf8e6",fg='red').grid(column=8,row=0,padx=30,pady=5)

        Label(G_frame2,text="Permanent Address ",font=('bold italic',10,'bold'),bg="#faf8e6",fg='red').grid(column=9,row=0,padx=5,pady=5)

        Label(G_frame2,text="Pin Code:- ",font=('bold italic',10,'bold'),bg="#faf8e6",fg='red').grid(column=10,row=0,padx=5,pady=5)


        def bck_main():
           window5.destroy()
           main()
        Button(window5,text="<<Back",font=('bold italic',14,'bold'),border=0,bg="#faf8e6",fg="red",bd=10,width=12,command=bck_main).place(x=1230,y=650)

        window5.mainloop()
    


    def deletedata():
        window4.destroy()
        window6=Tk()
        window6.title("Student data")
        window6.geometry('1280x720+150+80')
        window6.configure(bg="#6bc9e8")
        window6.resizable(False,False)
        
        
        G_frame6=Frame(window6,width=1230,height=130,bg="#faf8e6")
        G_frame6.place(x=25,y=30)

        image_bck=PhotoImage(file='ctlogo.png')
        Label(G_frame6,image=image_bck,border=0,bg="#faf8e6").place(x=500,y=20)
        Label(G_frame6,text="www.Ctinstitute.com",bg="#faf8e6",fg='black',font=('bold italic',10,'bold')).place(x=1000,y=60)
        Label(G_frame6,text="Email:sushilr051@gmail",bg="#faf8e6",fg='black',font=('bold italic',8,'bold')).place(x=1000,y=80)
        Label(G_frame6,text="Phone No:93345-56979",bg="#faf8e6",fg='black',font=('bold italic 400',8,'bold')).place(x=1000,y=100)


        G_frame7=Frame(window6,width=1230,height=510,bg="#faf8e6")
        G_frame7.place(x=25,y=180)

        Label(G_frame7,text="Registration Id:",font=('bold italic',10,'bold'),bg="#faf8e6").place(x=40,y=30)
        d_regid=Entry(G_frame7,width=25,fg='black',border=.5,bg='white',font=('bold italic',14,'bold',))
        d_regid.place(x=180,y=30)

        Label(G_frame7,text="Student Name:",font=('bold italic',10,'bold'),bg="#faf8e6").place(x=520,y=30)
        d_name=Entry(G_frame7,width=25,fg='black',border=.5,bg='white',font=('bold italic',14,'bold',))
        d_name.place(x=660,y=30)
        
        def deleted():
            cursor.execute("DELETE FROM offical_data WHERE reg_id='"+d_regid.get()+"'")
            cursor.execute("DELETE FROM personal_data WHERE reg_id='"+d_regid.get()+"'")
            cursor.execute("DELETE FROM Acadmic_data WHERE reg_id='"+d_regid.get()+"'")
            connection.commit()
            messagebox.showinfo('info',"Data deleted of Reg id: "+d_regid.get())


        # def update():
        #     cursor.execute("UPDATE FROM offical_data WHERE reg_id='"+d_regid.get()+"'")
        #     cursor.execute("UPDATE FROM personal_data WHERE reg_id='"+d_regid.get()+"'")
        #     cursor.execute("UPDATE FROM Acadmic_data WHERE reg_id='"+d_regid.get()+"'")
        #     connection.commit()
        #     messagebox.showinfo('info',"Data UPDATE of Reg id: "+d_regid.get())


        def back():
            window6.destroy()
            main()
        del_btn=Button(G_frame7,text="Delete Data",font=('bold italic',10,'bold'),border=0.5,bg="#ffa857",fg="white",width=12,command=deleted).place(x=1050,y=25)
        Button(G_frame7,text="<<Back",font=('bold italic',10,'bold'),border=0.5,bg="#faf8e6",fg="red",width=12,bd=10,command=back).place(x=1050,y=450)
        window6.mainloop()

    Button(M_frame2,text="Delete Data",font=('bold italic',20,'bold'),bg="#faf8e6",fg="orange",bd=10,command=deletedata).place(x=0,y=300)
    Button(M_frame2,text="New Registration",font=('bold italic',20,'bold'),bg="#faf8e6",fg="orange",bd=10,command=student_reg).place(x=0,y=0)
    Button(M_frame2,text=" Get Data",font=('bold italic',20,'bold'),bg="#faf8e6",fg="orange",bd=10,command=getdata).place(x=1069,y=0)
    Button(M_frame2,text="Show all data",font=('bold italic',20,'bold'),bg="#faf8e6",fg="orange",bd=10,command=alldata).place(x=1011,y=300)
    # Button(M_frame2,text="update data",font=('bold italic',20,'bold'),bg="#faf8e6",fg="orange",bd=10,command=).place(x=510,y=250)

    Label(M_frame2,bg="#faf8e6",fg="black",font=(14),text="SmartPath is an innovative student registration software designed to simplify the process of enrolling in higher education programs.\n With a user-friendly interface and \nrobust functionality, SmartPath helps students navigate their academic journey with ease and confidence.").place(x=32,y=410)
    
    window4.mainloop()
signup_reg()

window.mainloop()
