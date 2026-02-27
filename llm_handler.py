"""
LLM Handler module for OpenAI API integration.
Interprets voice commands using GPT model.
"""

import openai
from config import OPENAI_API_KEY


def interpret_command(command_text):
    """
    Uses OpenAI API to interpret a voice command and extract intent.
    
    Args:
        command_text (str): The voice command text to interpret.
    
    Returns:
        str: A simplified intent string (e.g., "patient_info", "move_forward", "unknown").
    """
    if not command_text:
        return "unknown"
    
    try:
        openai.api_key = OPENAI_API_KEY
        
        prompt = f"""Analyze this command and return only one of these intents: 
        - "patient_info" if asking about a patient
        - "move_forward" if asking robot to move forward
        - "move_backward" if asking robot to move backward
        - "move_left" if asking robot to turn left
        - "move_right" if asking robot to turn right
        - "unknown" if none of the above
        
        Command: "{command_text}"
        
        Return only the intent word."""
        
        response = openai.Completion.create(
            model="text-davinci-003",
            prompt=prompt,
            max_tokens=10,
            temperature=0.3
        )
        
        intent = response.choices[0].text.strip().lower()
        return intent
    
    except Exception as e:
        print(f"Error during LLM interpretation: {e}")
        return "unknown"
