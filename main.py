import streamlit as st

st.title("Calculator")
st.write("Enter two numbers")

# Input numbers
num1 = st.number_input("Number 1")
num2 = st.number_input("Number 2")

# Buttons
st.write("Click any button:")
col1, col2 = st.columns(2)

with col1:
    if st.button("Add"):
        result = num1 + num2
        st.write(f"Answer: {num1} + {num2} = {result}")

with col2:
    if st.button("Subtract"):
        result = num1 - num2
        st.write(f"Answer: {num1} - {num2} = {result}")

col3, col4 = st.columns(2)

with col3:
    if st.button("Multiply"):
        result = num1 * num2
        st.write(f"Answer: {num1} × {num2} = {result}")

with col4:
    if st.button("Divide"):
        if num2 == 0:
            st.write("Error: Cannot divide by zero")
        else:
            result = num1 / num2
            st.write(f"Answer: {num1} ÷ {num2} = {result}")

# Project name at bottom
st.write("---")
st.write("Calculator Project")