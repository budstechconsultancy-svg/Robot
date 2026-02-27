"""
Configuration file for raspi_robot_project.
Stores API keys and database path.
"""

import os

# OpenAI API Key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your-api-key-here")

# Database path
DB_PATH = "patients.db"
