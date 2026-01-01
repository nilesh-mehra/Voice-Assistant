from flask import Flask, request, send_from_directory, jsonify
import webbrowser, subprocess, os, time, platform
import pyttsx3

app = Flask(__name__, static_folder='.')
engine = pyttsx3.init()

def speak(text):
    try:
        engine.say(text)
        engine.runAndWait()
    except:
        pass

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/command', methods=['POST'])
def command():
    data = request.get_json()
    text = (data.get('text') or '').strip()
    ltext = text.lower()
    reply = "Sorry, I didn't get that."
    result = {}

    if not ltext:
        reply = "Please say or type a command."
        result['reply'] = reply
        speak(reply)
        return jsonify(result)

    if ltext.startswith("search google for"):
        q = ltext.replace("search google for", "").strip()
        url = f"https://www.google.com/search?q={q.replace(' ', '+')}"
        webbrowser.open(url)
        reply = f"Searching Google for {q}"
        result["open_url"] = url

    elif ltext.startswith("search wikipedia for"):
        q = ltext.replace("search wikipedia for", "").strip()
        url = f"https://en.wikipedia.org/wiki/{q.replace(' ', '_')}"
        webbrowser.open(url)
        reply = f"Opening Wikipedia page for {q}"
        result["open_url"] = url

    elif ltext.startswith("search images for"):
        q = ltext.replace("search images for", "").strip()
        url = f"https://www.google.com/search?tbm=isch&q={q.replace(' ', '+')}"
        webbrowser.open(url)
        reply = f"Searching images for {q}"
        result["open_url"] = url

    elif ltext.startswith("open youtube") or ltext == "youtube":
        url = "https://www.youtube.com"
        webbrowser.open(url)
        reply = "Opening YouTube"
        result["open_url"] = url

    elif ltext.startswith("play youtube"):
        q = ltext.replace("play youtube", "").strip()
        url = f"https://www.youtube.com/results?search_query={q.replace(' ', '+')}"
        webbrowser.open(url)
        reply = f"Playing YouTube results for {q}"
        result["open_url"] = url

    elif "what time" in ltext or "what is the time" in ltext:
        t = time.strftime("%I:%M %p")
        reply = f"The current time is {t}"

    elif "joke" in ltext:
        reply = "Why do programmers prefer dark mode? Because light attracts bugs!"

    elif ltext.startswith("open "):
        target = ltext.replace("open ", "").strip()

        if "." in target or "http" in target:
            url = target if target.startswith("http") else "https://" + target
            webbrowser.open(url)
            reply = f"Opening {target}"
            result["open_url"] = url

        elif target in ["notepad", "notepad.exe"]:
            if platform.system() == "Windows":
                subprocess.Popen(["notepad.exe"])
                reply = "Opening Notepad"
                result["local"] = True

        elif target in ["calculator", "calc"]:
            if platform.system() == "Windows":
                subprocess.Popen(["calc.exe"])
                reply = "Opening Calculator"
                result["local"] = True

        else:
            if os.path.exists(target):
                if platform.system() == "Windows":
                    os.startfile(target)
                else:
                    subprocess.Popen(["xdg-open", target])
                reply = f"Opening {target}"
                result["local"] = True
            else:
                reply = f"Cannot find {target}"

    else:
        url = f"https://www.google.com/search?q={ltext.replace(' ', '+')}"
        webbrowser.open(url)
        reply = f"I searched the web for {text}"
        result["open_url"] = url

    result["reply"] = reply
    speak(reply)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
