import streamlit as st

st.title("🧮 BMI Calculator")

# Input fields
name = st.text_input("Enter your name")
weight = st.number_input("Enter your weight in kilos", min_value=1.0, step=0.1)
height = st.number_input("Enter your height in meters", min_value=0.1, step=0.01)

if st.button("Calculate BMI"):
    BMI = weight / (height * height)

    st.write(f"**{name}**, your BMI is: **{BMI:.2f}**")

    if BMI > 0:
        if BMI < 18.5:
            st.info(f"{name}, you are **Underweight**")
        elif BMI <= 24.9:
            st.success(f"{name}, you are **Normal Weight**")
        elif BMI < 29.9:
            st.warning(f"{name}, you are **Overweight**")
        elif BMI < 34.9:
            st.error(f"{name}, you are **Obese**")
        elif BMI < 39.9:
            st.error(f"{name}, you are **Severely Obese**")
        elif BMI <= 40:
            st.error(f"{name}, you are **Morbidly Obese**")
        else:
            st.error("Enter Valid Inputs")
