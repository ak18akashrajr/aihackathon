import sys
import os

print(f"Python Executable: {sys.executable}")
print(f"Python Version: {sys.version}")
print(f"Sys Path: {sys.path}")

try:
    import autogen
    print(f"Autogen imported successfully: {autogen.__file__}")
except ImportError as e:
    print(f"Error importing autogen: {e}")
except Exception as e:
    print(f"An error occurred: {e}")

try:
    import pyautogen
    print("Imported pyautogen (unexpected)")
except ImportError:
    print("Could not import pyautogen (expected)")
