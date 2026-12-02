import pyttsx3 as pys

# jarvis text to speach
def say_(word):
    engine = pys.init()
    engine.say(word)
    engine.runAndWait()
