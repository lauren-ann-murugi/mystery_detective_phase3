# lib/helpers.py
# Small utilities used by the CLI for clean input and display.

import os
import sys

def clear_screen():
    # Best-effort clear; not critical if it fails
    try:
        os.system("cls" if os.name == "nt" else "clear")
    except Exception:
        pass

def input_int(prompt):
    """Safe integer input; returns None on invalid."""
    raw = input(prompt).strip()
    if not raw:
        return None
    try:
        return int(raw)
    except ValueError:
        print("Please enter a valid number.")
        return None

def pause(msg="Press Enter to continue..."):
    input(msg)
