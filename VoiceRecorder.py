import sounddevice

from scipy.io.wavfile import write

fs = 44100

seconds = 5  # Segundos de grabado
print("Grabando...")

record_voice = sounddevice.rec(int(seconds * fs), samplerate=fs, channels=2)

sounddevice.wait()

write("out.wav", fs, record_voice)
