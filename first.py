import streamlit as st
st.title("Registration Form")
with st.form("Form"):
    col1,col2=st.columns(2)
    fname=col1.text_input("First Name")
    lname=col2.text_input("Last Name")
    email=st.text_input("Enter your email")
    password=st.text_input("Enter Password")
    confirm_pwd=st.text_input("Confirm Password")
    c1,c2=st.columns(2)
    sdate=c1.date_input("Start date")
    ldate=c2.date_input("Last date")
    submit=st.form_submit_button("Submit")
if submit:
    st.write(fname)