#!/usr/bin/env python3
"""
Student Result Manager
A feature-rich command-line student records application using SQLite.

Python: 3.10+
Dependencies: Python standard library only.
Run: python student_result_manager.py
"""

from __future__ import annotations

import csv
from contextlib import closing
import logging
import math
import sqlite3
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Iterable

APP_NAME = "STUDENT RESULT MANAGER"
APP_VERSION = "2.0.0"
ROOT_DIR = Path(__file__).resolve().parent
DATA_DIR = ROOT_DIR / "data"
DB_PATH = DATA_DIR / "students.db"
LOG_PATH = DATA_DIR / "app.log"
BACKUP_DIR = DATA_DIR / "backups"
DEFAULT_SUBJECTS = ("Physics", "Chemistry", "Mathematics")
PASS_MARK = 33.0
MAX_MARK = 100.0

DATA_DIR.mkdir(exist_ok=True)
BACKUP_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger("student_result_manager")


class AppError(Exception):
    """Base class for expected application errors."""


class ValidationError(AppError):
    """Raised when user input or imported data is invalid."""


class StudentNotFoundError(AppError):
    """Raised when a requested student does not exist."""


@dataclass(frozen=True)
class Student:
    id: int
    name: str
    roll_number: str
    class_name: str
    physics: float
    chemistry: float
    mathematics: float
    created_at: str
    updated_at: str

    @property
    def total(self) -> float:
        return self.physics + self.chemistry + self.mathematics

    @property
    def percentage(self) -> float:
        return self.total / len(DEFAULT_SUBJECTS)

    @property
    def grade(self) -> str:
        if min(self.physics, self.chemistry, self.mathematics) < PASS_MARK:
            return "F"
        pct = self.percentage
        if pct >= 90:
            return "A+"
        if pct >= 80:
            return "A"
        if pct >= 70:
            return "B"
        if pct >= 60:
            return "C"
        if pct >= 50:
            return "D"
        return "E"

    @property
    def result(self) -> str:
        return "PASS" if min(
