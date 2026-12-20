import numpy  as np
import scipy.io.wavfile as wavfile
from scipy.signal import wiener

fs, data = wavfile.read('noisy_audio.wav')
data = data / np.max(np.abs(data))
filtered_data = wiener(data,noise = 1e-1)

filtered_data = np.int16(filtered_data * 32767).astype(np.int16)
wavfile.write('filtered_audio.wav', fs, filtered_data)