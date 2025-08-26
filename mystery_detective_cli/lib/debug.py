# lib/debug.py
# Quick interactive shell helpers during development.

from lib.db import session
from lib.db.models import Detective, Case, Suspect, Clue

def show_counts():
    print("Detectives:", session.query(Detective).count())
    print("Cases:", session.query(Case).count())
    print("Suspects:", session.query(Suspect).count())
    print("Clues:", session.query(Clue).count())

if __name__ == "__main__":
    show_counts()
