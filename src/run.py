import streamlit as st
import pandas as pd
from io import StringIO
import seaborn as sns
import json
import numpy as np 
import matplotlib.pyplot as plt
from PIL import Image

login_option =st.sidebar.radio("login/sign up",("login","sign up"))
if login_option == "login":
    with st.sidebar.form("login"):
        st.write("login here")
        username = st.text_input("username")
        password = st.text_input("password",type="password")
        submit_botton = st.form_submit_button("login")
        if submit_botton:
            pass
else:
    with st.sidebar.form("sign up"):
        st.write("sign up here")
        username = st.text_input("username")
        password = st.text_input("password",type="password")
        email = st.text_input("email")
        submit_botton = st.form_submit_button("sign up")
        if submit_botton:
            pass


#title
st.title(":zap: welcome to my first real project")

#banner
banner = Image.open("./data/python-banner.png")
st.image(banner)


col1,col2=st.columns(2)
col1.metric(label="telegram members",value="100000",delta="+5000")
col2.metric(label="website members",value="20000",delta="3000")


uploaded_file = st.file_uploader("Choose a file")

if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()
    st.write(bytes_data)

    stringio = StringIO(uploaded_file.getvalue().decode("utf-8"))
    st.write(stringio)

    string_data = stringio.read()
    st.write(string_data)

    dataframe = pd.read_csv(uploaded_file)
    st.write(dataframe)

with st.expander("statistic"):
    fig, ax = plt.subplots(1,1,figsize=(10,5))
    sns.histplot(np.random.randn(100),ax=ax)
    st.pyplot(fig)

with st.expander("user profile"):
    col1,col2=st.columns(2)
    col1.text_input("name")
    col2.text_input("location")
    st.camera_input("camera input",key="camera_input")


