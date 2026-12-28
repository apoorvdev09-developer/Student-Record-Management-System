import streamlit as st
import pandas as pd
import json
def duplica(roll1,students):
   duplicate=False
   for student in students:
     if roll1==student["Roll"]:
      duplicate=True
      break
   return duplicate

def load_data():
 try:
  with open("students.json","r") as file:
     data=json.load(file)
     st.session_state.students=data
 except (FileNotFoundError,json.JSONDecodeError):
  st.session_state.students=[]

def save_data(students):
   try:
      with open("students.json","w") as file:
         json.dump(students,file,indent=4)
   except FileNotFoundError as error:
      st.error(f"Unable to save data: {error}")

if "students" not in st.session_state:
  load_data()

def average(student):
  if len(st.session_state.students)==0:
    return None
  else:
   return sum(student["Marks"] for student in st.session_state.students)/len(st.session_state.students)
def maximum(student):
  if len(st.session_state.students)==0:
      return None
  else:
   return max(student["Marks"] for student in st.session_state.students)
st.sidebar.markdown(""" 
<h2 style='color:#3B82F6;'>🎓Student Hub</h2>
<p style='color:#94A3B8;'>Student Management Portal</p>
<hr>""",unsafe_allow_html=True)
st.sidebar.markdown("### Navigation")
def navigate(page):
   st.session_state.navigation=page
option=st.sidebar.radio("Select a Section",("Dashboard","Add Student","View Students","Search Student","Delete Student"),key="navigation",label_visibility="collapsed")
if option=="Dashboard":
        st.title("Welcome to Student Dashboard")
        st.caption("Your Centralised Student Management Dashboard")
        st.divider()
        col1,col2,col3=st.columns(3)
        with col1:
           with st.container(border=True):
            st.metric("Total Students:",len(st.session_state.students))
        with col2:
            for student in st.session_state.students:
              average_value=average(student)
              average_value=round(average_value,2)
            if average_value==0:
                with st.container(border=True):
                  st.metric("Average","None")
            else:
                with st.container(border=True):
                 st.metric("Average:",average_value)

        with col3:
         for student in st.session_state.students:
           maxim=maximum(student)
         if maxim==0:
             with st.container(border=True):
               st.metric("Highest Marks","None")
         else:
             with st.container(border=True):
              st.metric(
              "Highest Marks",
                     maxim
                     )
        st.divider()
        st.subheader("Recent Students")
        if st.session_state.students:
           df=pd.DataFrame(st.session_state.students)
           st.dataframe(
              df.tail(5),
              use_container_width=True,
                         hide_index=True
               )
        col4,col5,col6=st.columns(3)
        with col4:
           st.button( 
              "Register Student",
              on_click=navigate,
              args=("Add Student",)
           )
        with col5:
            st.button("Find Student",
                      on_click=navigate,
                      args=("Search Student",))
        with col6:
           st.button("View All Students",
                     on_click=navigate,
                     args=("View Students",))
        st.divider()
        st.title("Performance Overview")
        col1,col2,col3,col4=st.columns(4)
        with col1:
            st.metric("Excellent",sum(student["Marks"]>=90 for student in st.session_state.students))
            st.metric("Average",sum(50<=student["Marks"]<=74 for student in st.session_state.students))
                      
        with col2:
          st.metric("Good",sum(75<=student["Marks"]<=89 for student in st.session_state.students))
          st.metric("Needs Improvement",sum(student["Marks"]<50 for student in st.session_state.students))
if option=="Add Student":
 with st.container(border=True):
  st.subheader("Register New Student")
  Name=st.text_input("Student Name",placeholder="Enter student name")
  Name=Name.strip()
  col1,col2=st.columns(2)
  with col1:
   Roll=st.number_input("Roll Number",min_value=6,max_value=1000,placeholder="Enter roll number")
 with col2:
  Marks=st.number_input("Marks",min_value=0,max_value=100,placeholder="Enter Student Marks")

  if st.button("Add Student",use_container_width=True):
    if not Name.strip():
        st.error("Student Name Field Empty")
    if not all(word.isalpha() for word in Name.strip().split()):
                st.error("Enter Correct Name")
    else:
        student={
            "Name":Name,
            "Roll":Roll,
            "Marks":Marks
        }
        if Name.strip() and not duplica(Roll,st.session_state.students):
         st.session_state.students.append(student)
         save_data(st.session_state.students)
         st.success("Student Registered Successfully")
        else:
           st.warning("Duplicate Roll Number Detected!")
#VIEW STUDENTS
with st.container(border=True):
 st.header("All Students")
 st.caption("Manage and explore all registed student records")
 col1,col2=st.columns(2)
 with col1:
   st.metric("Total Students",len(st.session_state.students))
 with col2:
   for student in st.session_state.students:
    average_value=average(student)
   if average_value==0:
     st.metric("Average",average_value)
   else:
    st.metric("Average",average_value)
 with st.container(border=True):
  if option=="View Students":
   st.header("Student Directory")
   st.caption("All Registered Records")
   st.write(len(st.session_state.students),"students")
   df=pd.DataFrame(st.session_state.students)
   st.dataframe(df)

 ##SEARCH A STUDENT
if option=="Search Student":
 st.title("Find a Student")
 st.caption("Search the student database using a roll number")
 with st.container(border=True):
  st.header("Student Lookup")
  Search=st.text_input("Roll Number",placeholder="Enter Student Roll  Number")
  found=False
  if st.button("Search Student",use_container_width=True):
   if not Search.strip():
       st.warning("Enter a roll number")
   else:
    for student in st.session_state.students:
      if Search==str(student["Roll"]):
         with st.container(border=True):
          st.success("Student Profile")
          st.metric("Name",student["Name"])
          st.divider()
          col1,col2=st.columns(2)
          with col1:
           st.metric("Roll Number",student["Roll"])
          with col2:
           st.metric("Marks",f"{student["Marks"]}/100")
         found=True
         break
    if not found:
         st.error("Student Not Found")
if option=="Delete Student":
#DELETE
 st.title("Delete Student Record")
 st.caption("Manage and remove student records from your database.")
 st.divider()
 @st.dialog("Confirm Deletion")
 def confirm_delele(student):
  st.write("Are you sure you want to delete this student record?")
  st.write(f'Name: {student["Name"]}')
  st.write(f'Roll: {student["Roll"]}')
  st.write(f'Marks: {student["Marks"]}')
  if st.button("Confirm"):
    st.success("Student Deleted")
    st.session_state.students.remove(student)
    save_data(st.session_state.students)
    st.success("Student Record Deleted Successfully")
  if st.button("Cancel"):
    st.rerun()
 with st.container(border=True):
  st.header("Remove Student")
  st.caption("Enter the roll number of the student you want to delete.")
  delete=st.text_input("Student Roll Number",placeholder="Enter the roll number of the student")
  found=False
  st.error("Warning :Deleting a student permanently removes their record from the database")
  if st.button("🗑️Delete Record",use_container_width=True):
   if not delete.strip():
          st.warning("Enter a roll number")
   else:
    for student in st.session_state.students:
     if delete==str(student["Roll"]):

      found=True
      confirm_delele(student)
    if not found:
      st.error("Student Not Found")
 df=pd.DataFrame(st.session_state.students)
 st.dataframe(df)  
