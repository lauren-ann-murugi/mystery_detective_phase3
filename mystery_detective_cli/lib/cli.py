# lib/cli.py
# Main CLI: login/register, view cases, investigate, interview suspects, accuse, and show verdicts.

from getpass import getpass
from lib.db import session, Base, engine
from lib.db.models import Detective, Case, Suspect, Clue
from lib.helpers import clear_screen, input_int, pause

# --------------------------------------------------
# Interview scripts: per-case, per-suspect Q&A
# --------------------------------------------------
INTERVIEWS = {
    "The Haunted Mansion": {
        "The Butler": [
            ("Where were you during the crime?", "I was polishing the silverware in the kitchen."),
            ("Did you hear anything strange?", "Just footsteps, but I assumed it was Lady Grey.")
        ],
        "Lady Grey": [
            ("Where were you during the crime?", "I was in my room reading."),
            ("Can anyone confirm your alibi?", "The maid saw me, but she is away now.")
        ],
    },
    "The Missing Necklace": {
        "Mr Black": [
            ("Where were you during the gala?", "Near the bar, enjoying a quiet drink."),
            ("Did you notice anything odd in the dressing room?", "Only that Ms. White seemed nervous when she left."),
        ],
        "Ms. White": [
            ("Where were you during the gala?", "Chatting with guests in the main hall."),
            ("Why were you seen near the dressing room?", "I went to adjust my necklace, but then realized it was missing!"),
        ],
    },
    "The Poisoned Tea": {
        "Mr. Green": [
            ("Where were you when the tea was being prepared?", "I was in the library... alone. I prefer my books over gossip."),
            ("Did you see who poured the tea?", "Mrs. Scarlet was holding the tray, but she claimed the maid prepared it."),
            ("Why were traces of poison found on your handkerchief?", "I... spilled some medicine earlier. You can’t think I’d poison anyone!"),
        ],
        "Mrs. Scarlet": [
            ("Why were you carrying the tray of tea?", "The maid was late, and I didn’t want to appear rude. I simply served it."),
            ("Mr. Green says you poured the tea yourself. Is that true?", "He’s lying! I only handed the cups around; I never touched the teapot."),
            ("Why did the maid say you asked her to fetch sugar from the pantry just before tea?", "That’s nonsense! I only asked for a spoon, nothing more."),
        ],
    },
}

# --------------------------------------------------
# Verdicts for role-play "court outcome"
# accused_name -> (is_guilty, text)
# --------------------------------------------------
VERDICTS = {
    "The Haunted Mansion": {
        "The Butler": (True, "The Butler was guilty! He confessed after the footprints matched his shoes."),
        "Lady Grey": (False, "Lady Grey was innocent. The maid later confirmed her alibi, and the prints didn't match."),
    },
    "The Missing Necklace": {
        "Mr. Black": (False, "Mr. Black was innocent. His time at the bar was confirmed by witnesses."),
        "Ms. White": (True, "Ms. White was guilty! Her fingerprints were found on the broken clasp of the missing necklace."),
    },
    "The Poisoned Tea": {
        "Mr. Green": (False, "Mr. Green was innocent. His handkerchief contained medicine, not poison."),
        "Mrs. Scarlet": (True, "Mrs. Scarlet was guilty. She dismissed the maid, poured the poisoned tea, and her lies gave her away."),
    },
}

# --------------------------------------------------
# Setup DB schema if missing
# --------------------------------------------------
Base.metadata.create_all(engine)

# --------------------------------------------------
# Auth
# --------------------------------------------------
def register():
    clear_screen()
    print("== Register Detective ==")
    username = input("Username: ").strip()
    if not username:
        print("Username cannot be empty.")
        return
    password = getpass("Password: ").strip()
    if not password:
        print("Password cannot be empty.")
        return

    if session.query(Detective).filter_by(username=username).first():
        print("That username is already taken.")
        return

    det = Detective(username=username, password=password)
    session.add(det)
    session.commit()
    print(f"Detective {username} registered.")
    pause()

def login():
    clear_screen()
    print("== Login ==")
    username = input("Username: ").strip()
    password = getpass("Password: ").strip()
    det = session.query(Detective).filter_by(username=username, password=password).first()
    if not det:
        print("Invalid credentials.")
        pause()
        return None
    print(f"\nHello, Detective {det.username}!\n")
    pause("Press Enter to open your case board...")
    return det

# --------------------------------------------------
# Menus
# --------------------------------------------------
def main_menu():
    while True:
        clear_screen()
        print("Welcome to Mystery Detective System")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            register()
        elif choice == "2":
            det = login()
            if det:
                detective_menu(det)
        elif choice == "3":
            print("Goodbye, Detective.")
            return
        else:
            print("Invalid choice.")
            pause()

def detective_menu(det):
    while True:
        clear_screen()
        print(f"Detective: {det.username}")
        print("1. View Cases")
        print("2. Investigate a Case")
        print("3. Logout")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            view_cases()
        elif choice == "2":
            investigate_case(det)
        elif choice == "3":
            return
        else:
            print("Invalid choice.")
            pause()

# --------------------------------------------------
# Case listing and investigating
# --------------------------------------------------
def view_cases():
    clear_screen()
    cases = session.query(Case).order_by(Case.id).all()
    if not cases:
        print("No cases available.")
        pause()
        return
    print("Available Cases:")
    for c in cases:
        print(f"- [{c.id}] {c.title} ({c.status})")
        print(f"  {c.description}")
    pause()

def investigate_case(det):
    clear_screen()
    cases = session.query(Case).order_by(Case.id).all()
    if not cases:
        print("No cases available.")
        pause()
        return

    print("Available Cases:")
    for c in cases:
        print(f"- [{c.id}] {c.title}")
        print(f"  {c.description}")
    case_id = input_int("\nEnter Case ID to investigate: ")
    if not case_id:
        return
    case = session.get(Case, case_id)
    if not case:
        print("Invalid Case ID.")
        pause()
        return

    # Show details
    while True:
        clear_screen()
        print(f"Investigating Case: {case.title}\n")
        print("Suspects:")
        for s in case.suspects:
            print(f"- {s.name}")
        print("\nClues:")
        for cl in case.clues:
            print(f"- {cl.description}")

        print("\nWhat would you like to do?")
        print("1. Interview Suspects")
        print("2. Accuse Someone")
        print("3. Return to Menu")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            interview_suspects(case)
        elif choice == "2":
            accuse_someone(case)
            return
        elif choice == "3":
            return
        else:
            print("Invalid choice.")
            pause()

# --------------------------------------------------
# Interviews and Accusations
# --------------------------------------------------
def interview_suspects(case):
    clear_screen()
    scripts = INTERVIEWS.get(case.title)
    if not scripts:
        print("No predefined interviews for this case.")
        pause()
        return

    for suspect in case.suspects:
        name = suspect.name
        qa = scripts.get(name)
        print(f"Interviewing {name}:")
        if not qa:
            print("No specific questions on file. Ask your own!")
        else:
            for q, a in qa:
                print(f"Q: {q}")
                print(f"A: {a}")
        print()
    pause("Interviews complete. Press Enter to continue...")

def accuse_someone(case):
    clear_screen()
    print(f"Accuse in: {case.title}\n")
    suspects = list(case.suspects)
    if not suspects:
        print("No suspects to accuse.")
        pause()
        return

    for idx, s in enumerate(suspects, start=1):
        print(f"{idx}. {s.name}")
    choice = input_int("\nEnter number of the suspect to accuse: ")
    if not choice or choice < 1 or choice > len(suspects):
        print("Invalid selection.")
        pause()
        return

    accused = suspects[choice - 1].name
    # Fetch verdict text
    verdict_map = VERDICTS.get(case.title, {})
    is_guilty, text = verdict_map.get(accused, (None, "The court could not reach a verdict."))

    print("\nCourt Verdict:")
    print(text)

    # Mark case solved if the accusation was correct
    if is_guilty is True:
        case.status = "Solved"
        session.commit()
        print(f"\nCase '{case.title}' marked as Solved.")
    elif is_guilty is False:
        print("\nThat accusation was incorrect. The case remains open.")
    else:
        print("\nInsufficient data to determine guilt.")

    pause()

# --------------------------------------------------
# Entry point
# --------------------------------------------------
if __name__ == "__main__":
    main_menu()
