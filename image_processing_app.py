# Modules Download
import streamlit as st
import cv2
import numpy as np
# Processing Functions
def do_nothing(img):
     return img

def gray_image(img):
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        processed = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
        return processed

def select_channel(img,channel):
     b,g,r = cv2.split(img)
     channels = {
          'B': b,
          'G': g,
          'R': r
     }
     processed = cv2.cvtColor(channels[channel], cv2.COLOR_GRAY2BGR)
     return processed

def convolution_blur(img,kernelsize):
        kernelsizes = {
             '3x3': (3,3),
             '7x7': (7,7),
             '11x11': (11,11)
        }
        processed = cv2.blur(img, kernelsizes[kernelsize])
        return processed

# Menu arrays and dictionaries
processing_options = [
    'None',
    'Select channel',
    'Gray image',
    'Convlution Filter - Mean Blur'
]

processing_functions = {
    'None': do_nothing, 
    'Select channel':select_channel ,
    'Gray image': gray_image,
    'Convlution Filter - Mean Blur': convolution_blur
}

procesinng_parameters = {
     'Select channel': ['R','G','B'],
     'Convlution Filter - Mean Blur': ['3x3','7x7','11x11']

}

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