import os
import time
import subprocess
import json


# --- CONFIGURATION ---
WAKE_WORD = "Jarvis"
WHISPER_PATH = "./whisper.cpp/build/bin/whisper-cli"
MODEL_PATH = "./whisper.cpp/models/ggml-tiny.en.bin"
MUSIC_FILE_PATH = "./storage/shared/Music/" # Path to your local MP3


def speak(text):
    """Speaks offline using Android's native Text-to-Speech system Engine"""
    print(f"Assistant: {text}")
    #subprocess.run(["termux-tts-speak", text])

def listen_command():
    command=["termux-dialog", "speech", "-t", "Command please!", "-i", "Say the command to execute."]
    result=subprocess.run(command, capture_output=True, text=True)
    strdata=result.stdout
    data=json.loads(strdata)
    text=data["text"]
    print(text)
    return text

def get_match(options, text):
    highscr = 0
    scrs = {}
    selected=[]
    text=text.lower()
    cmdlist=text.split(" ")
    #print(f"Matching {text} with options:")
    for opt in options:
        #print(opt)
        scrs[opt]=0
        for cmdwrd in cmdlist:
            if cmdwrd.lower() in opt.lower():
                optscr=scrs[opt]=scrs[opt]+1
                if highscr==optscr:
                    selected.append(opt)
                elif highscr<optscr:
                    selected=[opt]
                    highscr=optscr
                print(f"Match for {cmdwrd} found in {opt}")
    print(selected)
    if len(selected)>1:
        return False, selected
    elif len(selected)<1:
        return False, selected
    elif len(selected)==1:
        return True, selected[0]
    return False, None

def get_result(command):
    result=subprocess.run(command, capture_output=True, text=True)
    result=result.stdout
    result=result.split("\n")
    #print(result)
    return result


def handle_command(text):
    print(f"Trying to handle command: {text}")
    if "play music" in text or "play song" in text:
         musiclist=get_result(["ls", "./storage/shared/Music"])
         condition, musicname = get_match(musiclist, text)
         subprocess.run(["termux-media-player", "play", MUSIC_FILE_PATH+str(musicname)])
         speak("Playing music.")
         return False
    elif "stop music" in text or "stop the music" in text:
        subprocess.run(["termux-media-player", "stop"])
        speak("Stopping the music.")
        return False
    elif "flash on" in text:
        subprocess.run(["termux-torch", "on"])
        return False
    elif "flash off" in text:
        subprocess.run(["termux-torch", "off"])
        return False
    elif "exit" in text:
        #subprocess.run(["logout"])
        return True
    else:
        print("Sorry, command not found")
        #speak("Command not recognized offline.")


# --- MAIN LOOP ---
print(f"Offline Assistant active. Listening locally for '{WAKE_WORD}'...")
speak(f"Offline system ready.")


while True:
    #audio_file = listen_chunk(duration=2)
    transcript = listen_command()
    
    condition=False
    if True: #WAKE_WORD in transcript:
        #pass
        #speak("Listening.")
        
        #command_audio = listen_chunk(duration=4)
        #command_text = transcribe_offline(command_audio)
        print(f"Local Transcript: {transcript}")
        
        condition=handle_command(transcript)
        
    #if os.path.exists(audio_file):
    #    os.remove(audio_file)
        
    time.sleep(0.1)
    if condition:
        break
    #input()
