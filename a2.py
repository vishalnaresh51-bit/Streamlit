import streamlit as st
st.title("Simple Calculator")
num1=st.number_input("Enter first number")
num2=st.number_input("Enter second number")
operation=st.selectbox("Select operation",["Add","Subtract","Multiply","Divide"])

if st.button("Calculate"):
    if operation=="Addition":
        result=num1+num2
        st.success(result)
    elif operation=="Subtract":
        result=num1-num2
        st.success(result)
    elif operation=="Multiply":
        result=num1*num2
        st.success(result)
    elif operation=="Divide":
        result=num1/num2
        st.success(result)

