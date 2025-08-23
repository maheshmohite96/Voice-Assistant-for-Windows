# text to voice convert
# jr ladies cha voice pahije asel tr ((engine.setProperty('voice', voices[1].id) ))ithe [1]karayche ani boys cha voice pahije asel tr [0].
import pyttsx3
import speech_recognition as sr  #speechrecognition install kele mhnun he import kele aahe
import eel
import os
import speak
import time

def speak(text):
    text = str(text)
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)   #he second voice pnwork honya sathi gheatle aahe
    engine.setProperty('rate', 174)  #rate(pyttsx)
    eel.DisplayMessage(text)  #he aapn voice command print karnyasathi gheatle aahe
    time.sleep(2)#he voice and text timing sathi aahe
    # print(voices)  #vs code vr output la speak kelel disay nko mhnun he ghetle nahi
    engine.say(text)
    engine.runAndWait()
    eel.receiverText(text) #voice text history pn chat madhe show honyasathi he use kele


def takecommand():

    r = sr.Recognizer()

    with sr.Microphone() as source:
        print('listening....')
        eel.DisplayMessage('listening....')
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source)
        
        audio = r.listen(source, 10, 6)

    try:
        print('recognizing')
        eel.DisplayMessage('recognizing....')
        query = r.recognize_google(audio, language='en-in')
        print(f"user said: {query}")
        eel.DisplayMessage(query)
        # speak(query)#vs code vr output la speak kelel disay nko mhnun he ghetle nahi
        # time.sleep(2)
       
    except Exception as e:
        return ""
    
    return query.lower()

@eel.expose
def allCommands(message=1):
    
    if message == 1:
        query = takecommand()
        print(query)
        eel.senderText(query)
    else:
        query = message
        eel.senderText(query)
    
    try:  #try fakt appla code execute n hota baher padayla nko mhnun gheatle aahe 
        # query = takecommand()
        # print(query)

        if "open" in query:
           # print("i run")
           from engine.features import openCommand
           openCommand(query)
        elif "on youtube" in query:
           from engine.features import PlayYoutube
           PlayYoutube(query)
           
           #### 10. create whatsapp command in command.py
        elif "send message" in query or "phone call" in query or "video call" in query:
            from engine.features import findContact, whatsApp
            flag = ""
            contact_no, name = findContact(query)
            if(contact_no != 0):

                if "send message" in query:
                    flag = 'message'
                    speak("what message to send")
                    query = takecommand()
                    
                elif "phone call" in query:
                    flag = 'call'
                else:
                    flag = 'video call'
                    
                whatsApp(contact_no, query, flag, name)
               
        else:
            from engine.features import chatBot
            chatBot(query)
    except:
        print("Error")
        
    eel.ShowHood()