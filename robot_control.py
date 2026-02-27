"""
Robot control module using gpiozero Robot class.
Controls motors connected to GPIO pins for movement.
"""

from gpiozero import Robot


# Initialize robot with GPIO pin numbers (adjust as needed for your setup)
# Format: Robot(left=(forward_pin, backward_pin), right=(forward_pin, backward_pin))
try:
    robot = Robot(left=(17, 18), right=(27, 22))
except Exception as e:
    print(f"Note: Robot initialization failed (may be normal on non-Raspberry Pi): {e}")
    robot = None


def move_robot(direction):
    """
    Moves the robot in the specified direction.
    
    Args:
        direction (str): Direction to move - "forward", "backward", "left", or "right".
    
    Returns:
        str: A message describing the action performed.
    """
    if robot is None:
        return f"Robot not available. Would execute: move {direction}"
    
    try:
        if direction == "forward":
            robot.forward()
            return "Moving forward"
        
        elif direction == "backward":
            robot.backward()
            return "Moving backward"
        
        elif direction == "left":
            robot.left()
            return "Turning left"
        
        elif direction == "right":
            robot.right()
            return "Turning right"
        
        else:
            return "Unknown direction"
    
    except Exception as e:
        print(f"Error moving robot: {e}")
        return "Failed to move robot"


def stop_robot():
    """
    Stops the robot's movement.
    
    Returns:
        str: A message indicating the stop action.
    """
    if robot is None:
        return "Robot not available. Would execute: stop"
    
    try:
        robot.stop()
        return "Robot stopped"
    
    except Exception as e:
        print(f"Error stopping robot: {e}")
        return "Failed to stop robot"
