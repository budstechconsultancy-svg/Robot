"""
Main orchestrator module for raspi_robot_project.
Coordinates workflow: voice input -> LLM interpretation -> database/robot control -> voice output.
"""

import sys
import re
from voice_input import listen_command
from voice_output import speak
from llm_handler import interpret_command
from database import get_patient_info, create_patients_table, insert_sample_patients
from robot_control import move_robot, stop_robot


def extract_patient_id(command_text):
    """
    Extracts a patient ID number from the command text.
    
    Args:
        command_text (str): The command text to search.
    
    Returns:
        int or None: The patient ID if found, otherwise None.
    """
    numbers = re.findall(r'\d+', command_text)
    if numbers:
        return int(numbers[0])
    return None


def process_command(command_text):
    """
    Processes a voice command and executes appropriate actions.
    
    Args:
        command_text (str): The voice command text to process.
    """
    if not command_text:
        speak("Sorry, I did not understand the command.")
        return
    
    # Get intent from LLM
    intent = interpret_command(command_text)
    print(f"Intent detected: {intent}")
    
    # Handle patient info request
    if "patient" in intent:
        patient_id = extract_patient_id(command_text)
        
        if patient_id is not None:
            patient_info = get_patient_info(patient_id)
            
            if patient_info:
                response = f"Patient {patient_info['name']}, age {patient_info['age']}, condition: {patient_info['condition']}"
                speak(response)
            else:
                speak(f"Patient {patient_id} not found.")
        else:
            speak("Please specify a patient ID number.")
    
    # Handle robot movement
    elif "move" in intent or "left" in intent or "right" in intent or "forward" in intent or "backward" in intent:
        # Extract direction from intent
        if "forward" in intent:
            action = move_robot("forward")
        elif "backward" in intent:
            action = move_robot("backward")
        elif "left" in intent:
            action = move_robot("left")
        elif "right" in intent:
            action = move_robot("right")
        else:
            action = "Unknown movement command"
        
        speak(action)
    
    # Handle unknown commands
    else:
        speak("Sorry, I did not understand the command.")


def main():
    """
    Main function that orchestrates the robot project workflow.
    """
    print("=== Raspi Robot Project ===")
    print("Initializing database...")
    
    # Initialize database
    create_patients_table()
    insert_sample_patients()
    print("Database ready.")
    
    print("Robot assistant is ready. Say a command or press Ctrl+C to exit.\n")
    
    try:
        while True:
            # Listen for voice command
            command_text = listen_command()
            
            if command_text:
                process_command(command_text)
            
            print()  # Add blank line for readability
    
    except KeyboardInterrupt:
        print("\nShutting down...")
        speak("Goodbye.")
        sys.exit(0)
    
    except Exception as e:
        print(f"Unexpected error: {e}")
        speak("An error occurred.")
        sys.exit(1)


if __name__ == "__main__":
    main()
