import streamlit as st
import mysql.connector


def get_connection():
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Neo@111107",
        port=3306,
        database="vysystem"
    )
    return con


st.title("Employee Management System")
menu = [
    "create",
    "read",
    "update",
    "delete"
]
choice = st.sidebar.selectbox("Menu", menu)
if choice == "create":
    st.subheader("Create employee record")
    emp_name = st.text_input("Employee Name")
    doj = st.date_input("Date of Joining")
    salary = st.number_input("Salary", min_value=0.0, step=1000.0)

    if st.button("add employee"):
        con = get_connection()
        cursor = con.cursor()
        query = "INSERT INTO emp (emp_name, doj, salary) VALUES (%s, %s, %s)"
        values = (emp_name, doj, salary)
        cursor.execute(query, values)
        con.commit()
        st.success("Employee added successfully")
        cursor.close()
        con.close()
