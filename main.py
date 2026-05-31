import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
duration = 5  # seconds
sample_rate = 44100  # Hz

print("Говори...")
recording = sd.rec(
  int(duration * sample_rate), # длительность записи в сэмплах
  samplerate=sample_rate,      # частота дискретизации
  channels=1,                  # 1 — это моно
  dtype="int16")               # формат аудиоданных
sd.wait()  # ждём завершения записи
wav.write("recording.wav", sample_rate, recording)  # сохраняем запись в файл
print("Запись завершена, теперь распознаем...")

recognizer = sr.Recognizer() 
translator = Translator()
with sr.AudioFile("recording.wav") as source:
    audio = recognizer.record(source)
try:
    text = recognizer.recognize_google(audio, language="ru-RU")
    print("Было сказано:", text)

    translated = translator.translate(text, dest='en')  # здесь 'en' — это английский
    print("🌍 Перевод на английский:", translated.text)
except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
    print("Не удалось распознать речь.")
except sr.RequestError as e:             # - если нет интернета или API недоступен
    print(f"Ошибка сервиса: {e}")


