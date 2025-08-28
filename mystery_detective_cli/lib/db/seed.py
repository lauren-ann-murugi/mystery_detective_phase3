# lib/db/seed.py
# Seed the database with role-play cases + suspects + clues.

from lib.db import engine, session, Base
from lib.db.models import Detective, Case, Suspect, Clue

def reset_tables():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

def seed():
    # --- Detectives (for login + case assignments) ---
    d2 = Detective(username="Lauren", password="1234")
    d3 = Detective(username="Sherlock", password="holmes")
    d4 = Detective(username="Enola", password="12345")
    session.add_all([d2, d3, d4])
    session.commit()  # commit early so IDs are available

    # --- Case 1: The Haunted Mansion ---
    c1 = Case(
        title="The Haunted Mansion",
        description="Strange events and a missing guest in an old mansion.",
        status="Open"
    )
    # Assign detective Enola
    c1.detective_id = d4.id

    s1a = Suspect(
        name="The Butler",
        alibi="I was polishing the silverware in the kitchen.",
        case=c1
    )
    s1b = Suspect(
        name="Lady Grey",
        alibi="I was in my room reading, though only the maid saw me.",
        case=c1
    )
    c1.clues.extend([
        Clue(description="Strange footprints in the corridor."),
        Clue(description="Diary with cryptic notes.")
    ])

    # --- Case 2: The Missing Necklace ---
    c2 = Case(
        title="The Missing Necklace",
        description="A priceless diamond necklace vanished during a gala.",
        status="Open"
    )
    # Assign detective Lauren
    c2.detective_id = d2.id

    s2a = Suspect(
        name="Mr. Black",
        alibi="I was near the gallery admiring the paintings.",
        case=c2
    )
    s2b = Suspect(
        name="Ms. White",
        alibi="I was chatting with the pianist in the hall.",
        case=c2
    )
    c2.clues.extend([
        Clue(description="Security cam shows a figure near the dressing room."),
        Clue(description="Glove fiber found near the jewelry case.")
    ])

    # --- Case 3: The Poisoned Tea ---
    c3 = Case(
        title="The Poisoned Tea",
        description="A socialite collapsed after drinking tea at a party.",
        status="Open"
    )
    # Assign detective Sherlock
    c3.detective_id = d3.id

    s3a = Suspect(
        name="Mr. Green",
        alibi="I was preparing desserts in the kitchen.",
        case=c3
    )
    s3b = Suspect(
        name="Mrs. Scarlet",
        alibi="I was entertaining guests in the lounge.",
        case=c3
    )
    c3.clues.extend([
        Clue(description="Teacup residue contains bitter almond scent."),
        Clue(description="Guest saw someone swap cups near the service table.")
    ])

    # Save everything
    session.add_all([
        c1, s1a, s1b,
        c2, s2a, s2b,
        c3, s3a, s3b
    ])
    session.commit()
    print("Database seeded with detectives (Lauren, Sherlock, Enola), cases, suspects, and clues.")

if __name__ == "__main__":
    reset_tables()
    seed()
