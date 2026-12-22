# Modules Download
import streamlit as st
import cv2
import numpy as np
from image_processing import *

# Default Variables 
option = None

# Streamlit UI
st.title("Camera Capture - Image Processing")
enable = st.checkbox("Enable camera")
picture = st.camera_input("Take a picture",disabled=not enable)

ProcessingOption_SelectBox = st.selectbox('Process',processing_options)

if procesinng_parameters.get(ProcessingOption_SelectBox):
    option = st.selectbox('Param',procesinng_parameters[ProcessingOption_SelectBox])

if picture:
    bytes_data = picture.getvalue()
    img = cv2.imdecode(
        np.frombuffer(bytes_data, np.uint8),
        cv2.IMREAD_COLOR
    )
    if option is None:
        processed = processing_functions[ProcessingOption_SelectBox](img)
    else:
        processed = processing_functions[ProcessingOption_SelectBox](
            img, option
        )
    st.image(
        cv2.cvtColor(processed, cv2.COLOR_BGR2RGB),
        use_container_width=True
    )