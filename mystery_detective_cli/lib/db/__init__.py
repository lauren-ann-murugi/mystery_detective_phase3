# lib/db/__init__.py
# Centralized database setup: engine, Base, Session, and a ready-to-use session.

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLite database file in project root
engine = create_engine("sqlite:///mystery.db", echo=False, future=True)

# Declarative Base that all models will inherit from
Base = declarative_base()

# Session factory
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

# App-wide session (simple for a CLI app)
session = SessionLocal()
