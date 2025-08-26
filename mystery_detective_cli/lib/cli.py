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
        "The Socialite's Niece": [
            ("Where were you during the gala?", "On the balcony taking calls."),
            ("Do you know about the dressing room?", "I only went there to fix my makeup, briefly.")
        ],
        "The Chauffeur": [
            ("Where were you during the gala?", "Waiting by the car out front."),
            ("Any reason glove fibers might be inside?", "My gloves? I never went in.")
        ],
    },
    "The Poisoned Tea": {
        "The Host": [
            ("Where were you during the tea service?", "In the kitchen preparing desserts."),
            ("Did you handle the victim’s cup?", "No, I let the staff handle service.")
        ],
        "Rival Socialite": [
            ("Do you dislike the victim?", "We compete, but I wouldn't harm them."),
            ("Were you near the service table?", "Only to grab a napkin, briefly.")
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
        "The Socialite's Niece": (True, "The Niece was guilty. Security footage and glove fibers tied her to the dressing room."),
        "The Chauffeur": (False, "The Chauffeur was innocent. Logs proved he never left the car zone."),
    },
    "The Poisoned Tea": {
        "Rival Socialite": (True, "The Rival Socialite was guilty. Cup swap evidence and cyanide traces sealed the case."),
        "The Host": (False, "The Host was innocent. Kitchen staff confirmed they never handled the victim’s cup."),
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
