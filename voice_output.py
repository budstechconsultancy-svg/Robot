"""
Voice output module using pyttsx3.
Converts text responses into spoken audio.
"""

import pyttsx3


def speak(text):
    """
    Converts text to speech and plays it.
    
    Args:
        text (str): The text to be spoken.
    """
    try:
        engine = pyttsx3.init()
        
        # Set properties (optional)
        engine.setProperty('rate', 150)  # Speed of speech
        engine.setProperty('volume', 0.9)  # Volume level
        
        print(f"Speaking: {text}")
        engine.say(text)
        engine.runAndWait()
    
    except Exception as e:
        print(f"Error during voice output: {e}")
