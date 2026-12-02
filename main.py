import webbrowser as wb
import random as rd
from click_handler import click_
from listen_handler import listen
from text_to_speach_handller import say_

singers = [
    "Arijit Singh songs",
    "Neha Kakkar songs",
    "Shreya Ghoshal songs",
    "Sonu Nigam songs",
    "Atif Aslam songs",
    "Armaan Malik songs",
    "Jubin Nautiyal songs",
    "Darshan Raval songs",
    "KK songs",
    "Mohit Chauhan songs",
    "Sunidhi Chauhan songs",
    "Badshah songs",
    "Yo Yo Honey Singh songs",
    "Kumar Sanu songs",
    "Udit Narayan songs"
]

while True:
    user_say = listen().lower().strip()

    if user_say == "":
        continue

    # 1. GREETING
    if any(word in user_say for word in [
        "hello", "hey", "hi", "good morning",
        "good afternoon", "good evening"
    ]):
        say_("Hello sir! Ada is here. How can I help you?")

    # 2. EMOTIONS
    elif any(word in user_say for word in [
        "happy", "excited", "feeling great"
    ]):
        say_("That's wonderful sir! Keep smiling.")

    elif any(word in user_say for word in [
        "sad", "upset", "lonely", "feeling low"
    ]):
        say_("I'm sorry sir. Would you like to talk about it?")

    elif any(word in user_say for word in [
        "angry", "frustrated", "irritated"
    ]):
        say_("Stay calm sir. Take a deep breath.")

    elif any(word in user_say for word in [
        "bored", "boring", "nothing to do"
    ]):
        say_("Let's do something interesting sir. How about listening to music?")

    elif any(word in user_say for word in [
        "tired", "exhausted", "sleepy"
    ]):
        say_("You should take some rest sir.")

    # 3. DAILY LIFE
    elif any(word in user_say for word in [
        "study", "learning", "learn something"
    ]):
        say_("Great sir! Keep learning and improving your skills.")

    elif any(word in user_say for word in [
        "work", "working", "productive"
    ]):
        say_("Let's focus on your work and complete it successfully.")

    elif any(word in user_say for word in [
        "sleep", "going to bed"
    ]):
        say_("Good night sir! Have a peaceful sleep.")

    elif any(word in user_say for word in [
        "break", "take rest", "relax"
    ]):
        say_("Sure sir! Take a short break and refresh your mind.")

    elif any(word in user_say for word in [
        "motivate me", "motivation", "give me confidence"
    ]):
        say_("Believe in yourself sir. Consistency is the key to success.")

    # 4. PERSONAL ASSISTANT
    elif any(word in user_say for word in [
        "your name", "who are you", "introduce yourself"
    ]):
        say_("I'm Ada, your personal AI assistant.")

    elif any(word in user_say for word in [
        "who created you", "your developer", "who made you"
    ]):
        say_("I was created by my developer to assist with everyday tasks.")

    elif any(word in user_say for word in [
        "what can you do", "your capabilities", "your features"
    ]):
        say_("I can assist you with daily tasks, conversations and computer operations.")

    elif any(word in user_say for word in [
        "thank you", "thanks", "thank you ada"
    ]):
        say_("You're always welcome sir!")

    elif any(word in user_say for word in [
        "bye", "goodbye", "see you"
    ]):
        say_("Goodbye sir! Ada will be waiting for you.")

    # 5. OPEN APPLICATION (Yahan elif lagaya hai)
    elif "open" in user_say:
        if "chrome" in user_say:
            app_name = "Chrome"
        elif "notepad" in user_say:
            app_name = "Notepad"
        elif "calculator" in user_say:
            app_name = "Calculator"
        elif "vs code" in user_say:
            app_name = "VS Code"
        else:
            app_name = None

        if app_name:
            say_(f"Opening {app_name} for you sir.")
            wb.open_new_tab(f"https://www.google.com/search?q={app_name}")
        else:
            say_("Which application should I open sir?")

    # 6. PLAY SONGS (Yahan bhi elif lagaya hai aur YouTube URL fix kiya hai)



    # 7. EXIT
    elif "stop" in user_say or "exit" in user_say:
        say_("Goodbye sir")
        break

    # 8. FALLBACK
    else:
        say_("DO NOT UNDERSTAND")
