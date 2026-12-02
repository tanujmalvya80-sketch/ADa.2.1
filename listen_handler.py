import speech_recognition as sr
from text_to_speach_handller import say_

#  listen function
def listen():
    # initialize sr
    r = sr.Recognizer()

    # enable microphone
    with sr.Microphone() as source:
        print("adjusting for ambient noise...")
        r.adjust_for_ambient_noise(source, duration=2)
        print("listening...")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        print("You said:", text)
        return text.lower()
    except sr.UnknownValueError:
        return ""  # Stay silent if nothing clear was heard
    except sr.RequestError as e:
        print(f"API error: {e}")
        say_("Sorry, network error")
        return ""
