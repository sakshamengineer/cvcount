import streamlit as st
import cv2
import numpy as np

st.set_page_config("CVCount",page_icon="🤖")

st.title("🤖 CVCOUNT ")
st.subheader("Count Objects By Photo")

def cvcount(img):
    filebytes = np.frombuffer(img.read(),dtype="uint8")
    img = cv2.imdecode(filebytes,1)
    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    blur = cv2.medianBlur(gray,3)
    _,thresh = cv2.threshold(blur,100,255,cv2.THRESH_OTSU)
    
    countors,_ = cv2.findContours(thresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(img,countors,-1,(0,255,0),3)
    img = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    st.image(img,caption=f"Objects Detected : {len(countors)}")


ch = st.radio("Choose an Option : ",["Upload an image","Take Photo"])

if ch == "Upload an image":
    image = st.file_uploader("Upload Your Image",["jpg","png","webp","jpeg"])

elif ch == "Take Photo":
    enable = st.checkbox("Enable Camera")
    image = st.camera_input("Take Photo",disabled= not enable)

if image:
    cvcount(image)
