"""
Voice input module using speechrecognition library.
Captures audio from microphone and converts to text.
"""

import speech_recognition as sr


def listen_command():
    """
    Listens for voice input from the microphone and converts it to text.
    
    Returns:
        str: The recognized text, or an empty string if recognition fails.
    """
    recognizer = sr.Recognizer()
    
    try:
        with sr.Microphone() as source:
            print("Listening for command...")
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source, timeout=5)
        
        # Try to recognize speech using Google Speech Recognition
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text.lower()
    
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
        return ""
    
    except sr.RequestError as e:
        print(f"Error with speech recognition service: {e}")
        return ""
    
    except Exception as e:
        print(f"Error during voice input: {e}")
        return ""
