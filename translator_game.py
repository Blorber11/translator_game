#СКАЧАТЬ ЧЕРЕЗ ТЕРМИНАЛ!
#pip install sounddevice scipy numpy SpeechRecognition
#pip install googletrans==4.0.0-rc1
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random

duration = 7  # секунды записи
sample_rate = 44100 #качество
cnt = 0

def translate(text):
    translator = Translator()
    translated = translator.translate(text, dest='ru')
    return translated.text

def record_and_translate():
    print("Говори...")
    recording = sd.rec(
    int(duration * sample_rate), # длительность записи в сэмплах
    samplerate=sample_rate,      # частота дискретизации
    channels=1,                  # 1 — это моно
    dtype="int16")               # формат аудиоданных
    sd.wait()  # ждём завершения записи

    wav.write("output.wav", sample_rate, recording)
    print("Запись завершена, теперь распознаём...")

    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio, language="en-EN")
        perevod = text.lower()
        print("Ты перевел как:", perevod)
        return perevod
    except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
        print("Не удалось распознать речь.")
    except sr.RequestError as e:             # - если нет интернета или API недоступен
        print(f"Ошибка сервиса: {e}")

words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце", "книга", "ручка", "вода", "рыба", "хлеб"],
    "medium": ["банан", "школа", "друг", "окно", "желтый", "погода", "машина", "завтрак", "одежда", "путешествие"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение", "ответственность", "независимость", "окружающая среда", "празднование", "достопримечательность"]
}

def random_word(level):
    c = random.choice(words_by_level[level])
    return c

print('Привет, сегодня мы сыграем в игру с переводом слов на английский(голосовая версия).')
score = 0
if score == 0:
    print('Мы начинаем!')
    print('Какой уровень ты хочешь проверить?')
    print('Всего есть три уровня: easy, medium, hard')
    playing = True
    while playing:
        level_ = input("Впиши сюда уровень:")
        level = level_.lower()
        d = random_word(level)
        print("Вот твое слово:", d)
        k = record_and_translate()
        p = translate(k)
        print(f"Вы сказали слово: {k}")
        ans = input("Правильно поняла наша программа? (да или нет):").lower()
        if ans == 'да':
            if p == d:
                print("Молодец, все правильно! Тебе добавлено 10 очков.")
                if level == 'hard':
                    score+=20
                elif level == 'medium':
                    score += 10
                else:
                    score += 5
                print("Твои очки сейчас:", score)
            else:
                print("Неправильно!") 
                score-=10
                cnt+=1
                if cnt == 1:
                    print("У тебя еще два права на ошибку!")
                if cnt == 2:
                    print("У тебя осталась одно право на ошибку!")
                print("Твой счёт:", score,)
        else:
            print("Извините, наша программа еще в бета режиме, поэтому ошибки возможны.")
        print("Хочешь сыграть еще?")
        again = input("Да или нет:").lower()
        if cnt == 3 or again != 'да':
            playing = False
            print("Игра закончена! Вот твой финальный счёт:", score)
            print("Спасибо за игру!")
else:
    print("Очень жаль, возвращайся, когда захочешь!")

#print('Hi, git!')
        
