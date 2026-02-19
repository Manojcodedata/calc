import streamlit as st
from calc import *

st.header("Calculator App")
st.write("This is a calculator app")
a=st.number_input("Enter first number")
b=st.number_input("Enter second number")
op=st.selectbox("select operator",["+","-","*","/","%",'//'])
submit=st.button("Calculate")
if submit:
        if op=="+":
            st.write("Result:",add(a,b))
        elif op=="-":
            st.write("Result:",subtract(a,b))
        elif op=="*":
            st.write("Result:",multiply(a,b))
        elif op=="/":
            st.write("Result:",divide(a,b))
        elif op=="%":
            st.write("Result:",modulus(a,b))
        elif op=='//':
            st.write("Result:",floor_div(a,b))
        else:
            st.write("Invalid operatorssss")
