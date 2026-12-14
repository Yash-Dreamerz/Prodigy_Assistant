import speech_recognition as sr
import pyttsx3
import pyjoker
import psutil
import requests
import wikipedia

import winsound
import subprocess
import time
import os
import re

# Speak Function
def spk(text):
    engine = pyttsx3.init()
    engine.setProperty("rate",140)
    engine.setProperty("volume",1)
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print(text)
    engine.say(text)
    engine.runAndWait()

r = sr.Recognizer() 
r.pause_threshold = 1.2

spk("Don't speak.... calibrating and adjusting")

with sr.Microphone() as source:
    r.adjust_for_ambient_noise(source, duration=2)

# Speech recognition
def s_re():

    with sr.Microphone() as source1:
        print("Speak now...")
        audio = r.listen(source1)

    try:
        text = r.recognize_google(audio)
        return (text)

    except sr.UnknownValueError:
        print("Could not understand audio")

    except sr.RequestError as e:
        print("Google API error:", e)

spk("Having Good Time Yash? Prodigy Assistant Online here....")

while True:

    os.system("cls")
    try:

        user_voice = s_re()
        if "help me" in user_voice or "help" in user_voice:
            spk("Prodigy assistant, How May i help?")


            user_input = s_re()
            if "time" in user_input or "timing" in user_input:
                spk(f"The Timing Right now is: {time.ctime()}")

            elif "shutdown the system" in user_input or "shut down the system" in user_input or "Shut down the system" in user_input or "Shutdown the system" in user_input:
                spk("Emergency ShutDown in Three Second")
                os.system("shutdown /s /t 3")

            elif "jokes" in user_input or "joke" in user_input:
                spk("finding Joke on internet!")
                spk((pyjoker.get_joke()))
                # print(pyjoker.get_joke(category="tech"))

            elif "timer" in user_input or "count down" in user_input or "countdown" in user_input:
                spk("Setting a Timer for 15 Min.")
                print("Timer is Going ON.....")
                print(time.sleep(15*60))
                winsound.Beep(10000,1000)
                time.sleep(1)
                spk("Timer is Over Dreamer. It's Time-up")
                
            elif "percentage" in user_input or "percent" in user_input:
                battery = psutil.sensors_battery()
                percentage = battery.percent
                spk(f"Got it, My Battery is {percentage} percent Charged")

            elif "battery" in user_input or "guardian" in user_input:
                spk("Turning ON your Battery Guardian")
                battery_Guardian_path = ("G:\My Drive\Programmings!\My Softwares!\Battery Guardian 3.o.exe")
                os.startfile(battery_Guardian_path)

            elif "Google" in user_input or "chrome" in user_input or "google chrome" in user_input:
                # Windows example for Google Chrome
                spk("Gotcha Dreamer, Opening Google Chrome!")
                chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
                subprocess.Popen(chrome_path)

            elif "question" in user_input or "questions" in user_input:
                spk("Let me know that question?: ")
                question = s_re()
                print("Taking control of your Internet.....")
                summary = wikipedia.summary(question, sentences=2)
                spk(summary)

            elif "introduce" in user_input or "introduction" in user_input:
                spk("Fine Dreamer. \nI am Prodigy Assistant created and coded by Yash Dreamer....")
                spk("Want to know more???")

            
            elif "works" in user_input or "functions" in user_input or "I don't know" in user_input:
                spk(f"\nhmm..... okay. I am not an Artificial Intelligence but just working on predefined instructions for some pre given works.\nTell me weather you want jokes, \nbattery work, \ninstant shutdown, \nTime and count downs, \nopening chrome, \nbattery percent OR \nopen battery guardian and even your normal google questions...., I am here to Help with all that!")
            
# elif -> weather for today + tommorow's weather:
# NEED TO CHANGE THE VOICE TO REAL ONE!
# menue or food of today?

            else:
                spk("please say Help me again!")
                print(user_input)
                time.sleep(1)

    except Exception as e:
        print("????")

# git diff and diff --staged check!