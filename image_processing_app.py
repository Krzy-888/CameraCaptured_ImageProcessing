# Modules Download
import streamlit as st
import cv2
import av
import threading
from streamlit_webrtc import webrtc_streamer, VideoProcessorBase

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

# Video Processong Class
class VideoProcessor(VideoProcessorBase):
    def __init__(self):
        self.option = 'None'
        self.parameter = None
        self.lock = threading.Lock()

    def update_settings(self, option, parameter):
        with self.lock:
            self.option = option
            self.parameter = parameter

    def recv(self, frame):
        img = frame.to_ndarray(format="bgr24")
        with self.lock:
            option = self.option
            parameter = self.parameter
        if parameter is None:
            processed = processing_functions[option](img)
        else:
            processed = processing_functions[option](
                img, parameter
            )
        return av.VideoFrame.from_ndarray(
            processed,
            format="bgr24"
        )
             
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
st.title("Kamera - przetwarzanie na żywo")
ctx = webrtc_streamer(
    key="camera",
    video_processor_factory=VideoProcessor,
    media_stream_constraints={
        "video": True,
        "audio": False
    },
        rtc_configuration={
    "iceServers": [
        {
            "urls": [
                "stun:stun.l.google.com:19302"
            ]
        }
        ]
    },
    async_processing=True
)


ProcessingOption_SelectBox = st.selectbox('Process',processing_options)

if procesinng_parameters.get(ProcessingOption_SelectBox):
    option = st.selectbox('Param',procesinng_parameters[ProcessingOption_SelectBox])
if ctx.video_processor:
    ctx.video_processor.update_settings(
        ProcessingOption_SelectBox,
        option
    )