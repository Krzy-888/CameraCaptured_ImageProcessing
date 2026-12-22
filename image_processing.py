# modules
import cv2
import numpy as np


# image processing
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

def convolution_previt_filter(img,orientation):
    kernel_vertical = np.array([[1, 0, -1],
                       [1, 0, -1],
                       [1, 0, -1]])
    kernel_horizontal = np.array([[1, 1, 1],
                       [0, 0, 0],
                       [-1, -1, -1]])
    kernel_diagonal_forward = np.array([[1, 1, 0],
                       [1, 0, -1],
                       [0, -1, -1]])
    kernel_diagonal_backward = np.array([[0, 1, 1],
                       [-1, 0, 1],
                       [-1, -1, 0]])
    orientations = {
        'Vertical': kernel_vertical,
        'Horizontal':kernel_horizontal,
        'Diagonal Forward':kernel_diagonal_forward,
        'Diagonal Backward':kernel_diagonal_backward
    }
    processed = cv2.filter2D(img, -1, orientations[orientation])
    return processed

# Menu arrays and dictionaries
processing_options = [
    'None',
    'Select Band',
    'Grayscale',
    'Convlution Filter - Mean Blur',
    'Convolution Filter - Previt'
]

processing_functions = {
    'None': do_nothing, 
    'Select Band':select_channel ,
    'Grayscale': gray_image,
    'Convlution Filter - Mean Blur': convolution_blur,
    'Convolution Filter - Previt': convolution_previt_filter,
}

procesinng_parameters = {
     'Select Band': ['R','G','B'],
     'Convlution Filter - Mean Blur': ['3x3','7x7','11x11'],
     'Convolution Filter - Previt': ['Vertical', 'Horizontal', 'Diagonal Forward', 'Diagonal Backward'],
}