import speech_recognition as sr
import webbrowser
import pyttsx3
import music_library
import json
import urllib.request
import urllib.error

# python -m pip install pocketsphinx

recognizer = sr.Recognizer()
engine = pyttsx3.init()

newsapi = "d093053d72bc40248998159804e0e67d"

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(command):
    command = command.lower()
    if "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "open facebook" in command:
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")
    elif "open twitter" in command:
        speak("Opening Twitter")
        webbrowser.open("https://www.twitter.com")
    elif "open instagram" in command:
        speak("Opening Instagram")
        webbrowser.open("https://www.instagram.com")
    elif "open gmail" in command:
        speak("Opening Gmail")
        webbrowser.open("https://mail.google.com")
    elif "open stackoverflow" in command:
        speak("Opening Stack Overflow")
        webbrowser.open("https://stackoverflow.com")
    elif "open github" in command:
        speak("Opening GitHub")
        webbrowser.open("https://github.com")
    elif "open reddit" in command:
        speak("Opening Reddit")
        webbrowser.open("https://www.reddit.com")
    elif "open linkedin" in command:
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")
    elif "open amazon" in command:
        speak("Opening Amazon")
        webbrowser.open("https://www.amazon.com")
    elif "open netflix" in command:
        speak("Opening Netflix")
        webbrowser.open("https://www.netflix.com")
    elif "open wikipedia" in command:  
        speak("Opening Wikipedia")
        webbrowser.open("https://www.wikipedia.org")
    elif "chat gpt" in command:
        speak("Opening Chat GPT")
        webbrowser.open("https://chat.openai.com")
    elif "open quora" in command:
        speak("Opening Quora")
        webbrowser.open("https://www.quora.com")
    elif "gemini" in command:
        speak("Opening Gemini")
        webbrowser.open("https://www.google.com/search?q=gemini+ai")
    elif "grok" in command:
        speak("Opening Grok")
        webbrowser.open("https://www.paloaltonetworks.com/grok")
    elif "open bing" in command:
        speak("Opening Bing")
        webbrowser.open("https://www.bing.com")
    elif "open duckduckgo" in command:
        speak("Opening DuckDuckGo")
        webbrowser.open("https://duckduckgo.com")
    elif "open yahoo" in command:
        speak("Opening Yahoo")
        webbrowser.open("https://www.yahoo.com")
    elif "open pinterest" in command:
        speak("Opening Pinterest")
        webbrowser.open("https://www.pinterest.com")
    elif "open twitch" in command:
        speak("Opening Twitch")
        webbrowser.open("https://www.twitch.tv")
    elif "open discord" in command:
        speak("Opening Discord")
        webbrowser.open("https://discord.com")
    elif "open spotify" in command:
        speak("Opening Spotify")
        webbrowser.open("https://www.spotify.com")
    elif "claude" in command:
        speak("Opening Claude")
        webbrowser.open("https://www.anthropic.com/claude")
    elif "roblox" in command:
        speak("Opening Roblox")
        webbrowser.open("https://www.roblox.com")
    elif "play" in command:
        # Extract the song name from the command
        song_name = command.replace("play", "").strip()
        if song_name in music_library.music:
            speak(f"Playing {song_name}")
            webbrowser.open(music_library.music[song_name])
        else:
            speak(f"Sorry, I couldn't find {song_name} in the music library.")

    elif "news" in command.lower():
        articles = []
        url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}"
        try:
            with urllib.request.urlopen(url, timeout=10) as response:
                data = json.loads(response.read().decode("utf-8"))
                articles = data.get("articles", [])
        except (urllib.error.URLError, json.JSONDecodeError) as error:
            print(f"Could not retrieve news: {error}")
        # Print the headlines
        for article in articles:
            speak(article['title'])
    
    else:
        speak("Sorry, I didn't understand that command.")

if __name__ == "__main__":
    speak("Initializing JARVIS. Please say 'JARVIS' to activate......")
    
while True:    
    # Listen for the activation word "JARVIS"
    # obtain audio from the microphone
    r = sr.Recognizer()
    
    print("Recognizing.......")
    try:
        with sr.Microphone() as source:
                print("Listening.......")
                audio = r.listen(source , timeout=4, phrase_time_limit= 1)
            
            # recognize word using google speech recognition
        word = r.recognize_google(audio)  # type: ignore[attr-defined]

        if word.lower() == "jarvis":
            print("Activated")
            speak("Yes, I am listening.")
            # Listen for commands after activation
            with sr.Microphone() as source:
                print("Jarvis is Listening.......")
                audio = r.listen(source)
                # recognize word using google speech recognition
                command = r.recognize_google(audio)  # type: ignore[attr-defined]

                processCommand(command)

    
    except sr.UnknownValueError:
        print("Jarvis could not understand audio")

    except sr.WaitTimeoutError:
        print("Jarvis listening timed out while waiting for phrase to start")
    
    except sr.RequestError as e:
        print("Could not request results from Jarvis service; {0}".format(e))