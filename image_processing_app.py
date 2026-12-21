import streamlit as st
import cv2
import av

from streamlit_webrtc import webrtc_streamer, VideoProcessorBase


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

processing_options = [
    'Select channel',
    'Gray image',
    'Convlution Filter - Mean Blur'
]

ProcessingOption_SelectBox = st.selectbox('Process',processing_options)

processing_functions = {
    'Select channel':select_channel ,
    'Gray image': gray_image,
    'Convlution Filter - Mean Blur': convolution_blur
}

procesinng_parameters = {
     'Select channel': ['R','G','B'],
     'Convlution Filter - Mean Blur': ['3x3','7x7','11x11']

}

if ProcessingOption_SelectBox != 'Gray image':
    option = st.selectbox('Param',procesinng_parameters[ProcessingOption_SelectBox])

class VideoProcessor(VideoProcessorBase):

    def recv(self, frame):
        img = frame.to_ndarray(format="bgr24")
        if ProcessingOption_SelectBox == 'Gray image':
            processed = processing_functions[ProcessingOption_SelectBox](img)
        else:
            processed = processing_functions[ProcessingOption_SelectBox](img,option)
        return av.VideoFrame.from_ndarray(
            processed,
            format="bgr24"
        )
             
st.title("Kamera - przetwarzanie na żywo")
enable = st.checkbox("Enable camera")
if enable:
    webrtc_streamer(
        key="camera",
        video_processor_factory=VideoProcessor,
        media_stream_constraints={
            "video": True,
            "audio": False
        },
        async_processing=True
    )