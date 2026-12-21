import cv2
import scipy.io.wavfile as wav
from scipy.signal import wiener 
import numpy as np

fs, signal = wav.read('noisy_audio.wav')
data = signal / np.max(np.abs(signal))
filtered_signal = wiener(data, noise=1e-1)

filtered_signal = np.int16(filtered_signal * 32767).astype(np.int16)
wav.write('filtered_audio.wav', fs, filtered_signal)
