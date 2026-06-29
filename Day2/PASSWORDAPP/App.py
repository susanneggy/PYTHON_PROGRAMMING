import streamlit as st
st.title("Password Analyzer")
password=st.text_input("enter password",type="password")
#st.button("Validate")
if st.button("Validate"):
    upper=lower=digit=special=False
    for ch in password:
        if ch.isupper():
            upper=True
        elif ch.islower():
            lower=True
        elif ch.isdigit():
            digit=True
        else:
            special=True
    if len(password)>=8 and upper and lower and special:
        st.success("Strong Password....Thank You!")
    else:
        st.error("Invalid Password")
    if not upper:
        st.write("Must contain uppercase")
    if not lower:
        st.write("Must contain lowercase")
    if not special:
        st.write("Must contain special case")
    if len(password)<8:
        st.write("Must contain 8 or more characters")