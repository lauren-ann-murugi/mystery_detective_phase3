# lib/db/seed.py
# Seed the database with three role-play cases + suspects + clues.

from lib.db import engine, session, Base
from lib.db.models import Detective, Case, Suspect, Clue

def reset_tables():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

def seed():
    # Optional demo detectives (for quick login)
    d1 = Detective(username="Asha", password="1234")
    d2 = Detective(username="Lauren", password="1234")
    session.add_all([d1, d2])

    # --- Case 1: The Haunted Mansion ---
    c1 = Case(
        title="The Haunted Mansion",
        description="Strange events and a missing guest in an old mansion."
    )
    s1a = Suspect(name="The Butler", alibi="Polishing the silverware in the kitchen.", case=c1)
    s1b = Suspect(name="Lady Grey", alibi="In her room reading; maid allegedly saw her.", case=c1)
    c1.clues.extend([
        Clue(description="Strange footprints in the corridor."),
        Clue(description="Diary with cryptic notes.")
    ])

    # --- Case 2: The Missing Necklace ---
    c2 = Case(
        title="The Missing Necklace",
        description="A priceless diamond necklace vanished during a gala."
    )
    s2a = Suspect(name="The Socialite's Niece", alibi="On the balcony taking calls.", case=c2)
    s2b = Suspect(name="The Chauffeur", alibi="Waiting by the car out front.", case=c2)
    c2.clues.extend([
        Clue(description="Security cam shows a figure near the dressing room."),
        Clue(description="Glove fiber found near the jewelry case.")
    ])

    # --- Case 3: The Poisoned Tea ---
    c3 = Case(
        title="The Poisoned Tea",
        description="A socialite collapsed after drinking tea at a party."
    )
    s3a = Suspect(name="The Host", alibi="Preparing desserts in the kitchen.", case=c3)
    s3b = Suspect(name="Rival Socialite", alibi="Chatting with guests in the lounge.", case=c3)
    c3.clues.extend([
        Clue(description="Teacup residue contains bitter almond scent."),
        Clue(description="Guest saw someone swap cups near the service table.")
    ])

    session.add_all([
        c1, s1a, s1b,
        c2, s2a, s2b,
        c3, s3a, s3b
    ])
    session.commit()
    print("Database seeded with detectives, cases, suspects, and clues.")

if __name__ == "__main__":
    reset_tables()
    seed()
