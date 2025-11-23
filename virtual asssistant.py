import speech_recognition as aa
import pyttsx3
import wikipedia
import pywhatkit
import datetime
import wikipedia

listener = aa.Recognizer()

machine = pyttsx3.init()

def talk(text):
    machine.say(text)
    machine.runAndWait()

def input_instruction():
    instruction = " "
    try:
        with aa.Microphone() as origin:
            print("listening....")
            speech = listener.listen(origin)
            instruction = listener.recognize_google(speech)
            instruction = instruction.lower()
            if "Jarvis" in instruction:
                instruction = instruction.replace('jarvis', " ")
                print(instruction)
                
        
    except Exception as e:
        print(f"Error recognizing speech: {e}")
    return instruction


def play_Jarvis():
    instruction = input_instruction()
    print(instruction)
    if "play" in instruction:
        song = instruction.replace('play', "")
        talk("Playing" + song)
        pywhatkit.playonyt(song)
    
    elif 'time' in instruction:
        time = datetime.datetime.now().strftime('%I:%M %p')
        talk("current time" + time)
        
    elif 'date' in instruction:
        date = datetime.datetime.now().strftime('%d/%m/%y')
        talk("Todays date is" + date)
        
    elif 'how are you' in instruction:
        talk('I am fine, how about you?')
        
    elif 'what is your name' in instruction:
        talk('My name is Jarvis, what can i do for you?')
        
    elif 'who is' in instruction:
        human = instruction.replace('who is', " ")
        info = wikipedia.summary(human, 1)
        print(info)
        talk(info)
        
    else: 
        talk('please repeat')
        
play_Jarvis()  