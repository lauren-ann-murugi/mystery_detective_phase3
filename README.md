# Mystery Detective CLI  

Hi there, I’m **Lauren**, and this is my **Mystery Detective CLI Project**.  
This is an interactive command-line game where you step into the shoes of a detective, investigate mysteries, question suspects, and uncover hidden clues.  

I built this project as part of my *Phase 3 software engineering journey*, using **Python + SQLAlchemy + SQLite** to handle the database and object relationships.
<img width="424" height="166" alt="Screenshot 2025-08-28 234346" src="https://github.com/user-attachments/assets/1df81b0d-f4e7-4c36-a9b4-0d996cd90f66" />
<img width="274" height="155" alt="Screenshot 2025-08-28 234424" src="https://github.com/user-attachments/assets/0f23391f-ef11-4c90-9321-c86b70d87112" />
<img width="617" height="253" alt="Screenshot 2025-08-28 234441" src="https://github.com/user-attachments/assets/de9c7600-e42f-4544-89ac-240896354352" />
<img width="576" height="393" alt="Screenshot 2025-08-28 234502" src="https://github.com/user-attachments/assets/fbe86fbd-5449-4a5e-874d-3c6354dbec24" />


---

## Features  
- Detective Login System – choose from existing detectives (Lauren, Sherlock, Enola).  
- Case Management – each detective is assigned to different cases.  
- Suspects with Alibis – every suspect has a unique story about where they were during the crime.  
- Clues – clues are linked to cases and can help solve mysteries.  
- Persistent Database – all cases, suspects, and clues are stored in `mystery.db` (SQLite).  

---

## Project Structure  
```
mystery_detective_cli/
│── lib/
│ ├── pycache/ # Auto-generated cache files
│ ├── db/
│ │ ├── pycache/ # Auto-generated cache files
│ │ ├── migrations/ # Alembic migrations
│ │ ├── init.py # Database engine, Base, and session setup
│ │ ├── models.py # SQLAlchemy models (Detective, Case, Suspect, Clue)
│ │ ├── seed.py # Resets & seeds database with detectives, cases, suspects, clues
│ │ └── alembic.ini # Alembic config for migrations
│ ├── cli.py # The main command-line interface
│ ├── debug.py # Debugging / testing helper file
│ └── helpers.py # Functions to create and interact with data
│── mystery.db # SQLite database (auto-generated after seeding)
│── alembic.ini # Root Alembic config
│── Pipfile # Dependency manager (Pipenv)
│── Pipfile.lock # Lockfile for dependencies
│── .gitignore # Git ignore file
│── venv/ # Virtual environment

```
---

## Installation & Setup  

# 1. Clone the repository  
   ```bash
   git clone <repo-link>
   cd mystery_detective_cli
  ```
# 2. Create and activate a virtual environment
```
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

# 3. Install dependencies
```
pip install sqlalchemy
```

# 4. Seed the database
```
cd lib/db
python seed.py
```
# 5. Run the CLI 
```
cd ..
python lib/cli.py
```

## Database Design
Detective: Login credentials and identity.

Case: Title, description, status, assigned detective.

Suspect: Linked to a case, each with an alibi.

Clue: Linked to a case, provides hints for solving mysteries.

## Example: Suspect Alibis in the Seed Data

Butler → "I was polishing the silverware in the kitchen."

Lady Grey → "I was in my room reading, though only the maid saw me."

Mr. Black → "I was near the gallery admiring the paintings."

Ms. White → "I was chatting with the pianist in the hall."

Mr. Green → "I was preparing desserts in the kitchen."

Mrs. Scarlet → "I was entertaining guests in the lounge."


## Future Improvements

Add interrogation mechanics (catch suspects lying).

Add case-solving outcomes (mark case as solved/unsolved).

Expand with more detectives, suspects, and mysteries.

Build a GUI version of the game.

## Lessons Learned
This project taught me how to:

Use SQLAlchemy ORM to map Python classes to database tables.

Design relationships between tables (One-to-Many, Many-to-One).

Seed and reset a database with structured demo data.

Build an interactive CLI tool with persistent data.

# Made by Lauren Ann






















