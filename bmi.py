import streamlit as st

st.title("Welcome to the BMI Calculator")

weight = st.number_input("Enter your weight in kg")
status = st.radio("Select your height format", ("cms", "meters","feet"))

try: 
 
 if status == "cms":
    height = st.number_input("Enter your height in cms")
    bmi = weight / ((height/100) ** 2)

 elif status == "meters":
    height = st.number_input("Enter your height in meters")
    bmi = weight / (height ** 2)

 else:
    height = st.number_input("Enter your height in feet")
    bmi = weight / ((height*3.28) ** 2)
except ZeroDivisionError:
    st.error("Height cannot be zero. Please enter a valid height.")

if (st.button("Calculate BMI")):

    if 'bmi' in locals():
        st.write(f"Your BMI is: {bmi:.2f}")
    else:
        st.error("Please enter valid weight and height to calculate BMI.")

    if bmi < 18.5:
        st.warning("You are underweight.")
    elif 18.5 <= bmi < 24.9:
        st.info("You have a normal weight.")
    elif 25 <= bmi < 29.9:
        st.warning("You are overweight.")
    else:
        st.error("You are obese.")
    
    st.balloons()
    


