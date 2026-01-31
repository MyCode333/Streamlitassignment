import streamlit as st
import pandas as pd

st.title("My First Assignment in streamlit")

# 1. Text
st.write("No.2 Welcome to my Streamlit project")

# 2. Text Input
name = st.text_input("No.3 Enter your name")

# 3. Number Input
age = st.number_input(" No.4 Enter your age", min_value=0, max_value=100)

# 4. Button
if st.button("Submit"):
    st.success(f" No.5 Hello {name}, you are {age} years old")

# 5. Table
data = {
    "Subject": ["Math", "Science", "English"],
    "Marks": [80, 85, 90]
}
df = pd.DataFrame(data)
st.table(df)

# 6. Text Area
message = st.text_area(" No.6 Write a message")
if message:
    st.write("Your message:", message)
