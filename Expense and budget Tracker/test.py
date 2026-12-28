import sqlite3
import unittest

from database import SCHEMA
from models import Expense
from tracker import ExpenseTracker


class TestTracker(unittest.TestCase):
    def setUp(self):  # runs before every test
        self.tracker = ExpenseTracker(":memory:")  # temporary database
        self.tracker.con.executescript(SCHEMA)

    def tearDown(self):  # runs after every test
        self.tracker.close()

    def test_add_and_total(self):
        self.tracker.add(Expense("Food", 250.50, "2026-12-27"))
        self.assertEqual(self.tracker.total(), 250.50)

    def test_zero_amount_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.tracker.add(Expense("Food", 0, "2026-12-27"))

    def test_delete_missing_id(self):
        self.assertFalse(self.tracker.delete(99))

    def test_over_budget(self):
        self.tracker.set_budget("Food", "2026-12", 500)
        self.tracker.add(Expense("Food", 600, "2026-12-27"))
        self.assertEqual(
            self.tracker.budget_status("2026-12"), [("Food", 50000, 60000)]
        )