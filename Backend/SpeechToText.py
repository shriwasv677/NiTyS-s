import speech_recognition as sr
from dotenv import dotenv_values
import mtranslate as mt

# Load environment variables
env_vars = dotenv_values(".env")
InputLanguage = env_vars.get("InputLanguage", "en-US")


def QueryModifier(Query):
    new_query = Query.lower().strip()
    query_words = new_query.split()
    question_words = ["how", "what", "who", "where", "when", "why", "which", "whose", "whom", "can you"]

    if any(word + " " in new_query for word in question_words):
        if query_words[-1][-1] in ['.', '?', '!']:
            new_query = new_query[:-1] + "?"
        else:
            new_query += "?"
    else:
        if query_words[-1][-1] in ['.', '?', '!']:
            new_query = new_query[:-1] + "."
        else:
            new_query += "."

    return new_query.capitalize()

def UniversalTranslator(Text):
    english_translation = mt.translate(Text, "en", "auto")
    return english_translation

def SpeechRecognition():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    print("Listening...")
    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio, language=InputLanguage)
        if InputLanguage.lower().startswith("en"):
            return QueryModifier(text)
        else:
            return QueryModifier(UniversalTranslator(text))
    except sr.UnknownValueError:
        return ""
    except sr.RequestError as e:
        return f"Could not request results; {e}"

# Run the assistant
if __name__ == "__main__":
    while True:
        Text = SpeechRecognition()
        print(Text)
