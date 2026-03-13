import sys
import os

# --- Resource Path Handling (PyInstaller Support) ---
def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))

    # Adjust path if called from a sub-directory like src/
    # This ensures that base_path points to the root directory
    if os.path.basename(base_path) == "src":
        base_path = os.path.dirname(base_path)
    return os.path.join(base_path, relative_path)
