# lib/db/models.py
# ORM models for Detective (login), Case, Suspect, and Clue.

from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from lib.db import Base

class Detective(Base):
    __tablename__ = "detectives"

    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)

    # Link to cases this detective is assigned to
    cases = relationship("Case", back_populates="detective")

    def __repr__(self):
        return f"<Detective(username={self.username})>"


class Case(Base):
    __tablename__ = "cases"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    status = Column(String, default="Open", nullable=False)

    # Make detective_id NOT NULL
    detective_id = Column(Integer, ForeignKey("detectives.id"), nullable=False)

    suspects = relationship(
        "Suspect",
        back_populates="case",
        cascade="all, delete-orphan"
    )
    clues = relationship(
        "Clue",
        back_populates="case",
        cascade="all, delete-orphan"
    )

    detective = relationship("Detective", back_populates="cases")

    def __repr__(self):
        return f"<Case(title={self.title}, status={self.status}, detective_id={self.detective_id})>"


class Suspect(Base):
    __tablename__ = "suspects"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    # Alibi must always be given now
    alibi = Column(Text, nullable=False)
    case_id = Column(Integer, ForeignKey("cases.id"), nullable=False)

    case = relationship("Case", back_populates="suspects")

    def __repr__(self):
        return f"<Suspect(name={self.name}, alibi={self.alibi}, case_id={self.case_id})>"


class Clue(Base):
    __tablename__ = "clues"

    id = Column(Integer, primary_key=True)
    description = Column(Text, nullable=False)
    case_id = Column(Integer, ForeignKey("cases.id"), nullable=False)

    case = relationship("Case", back_populates="clues")

    def __repr__(self):
        short = self.description if len(self.description) <= 20 else self.description[:20] + "..."
        return f"<Clue(description={short}, case_id={self.case_id})>"
