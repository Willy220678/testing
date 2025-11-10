import streamlit as st

st.title("My First Streamlit App")

name = st.text_input("What is your name?")
age = st.number_input("What is your age?")

if st.button("Save"):
    st.write(f"Your name is {name} and your age is {age}")
