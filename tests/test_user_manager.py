"""Tests for user_manager module."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
from user_manager import create_user, get_user, update_user, delete_user, authenticate, users


class TestUserManager(unittest.TestCase):

    def setUp(self):
        users.clear()

    def test_create_user(self):
        user = create_user("Alice", "alice@example.com", "password123", 30)
        self.assertEqual(user["name"], "Alice")
        self.assertEqual(user["email"], "alice@example.com")
        self.assertTrue(user["is_active"])

    def test_get_user(self):
        create_user("Bob", "bob@example.com", "secret", 25)
        user = get_user("bob@example.com")
        self.assertEqual(user["name"], "Bob")

    def test_update_user(self):
        create_user("Charlie", "charlie@example.com", "pass", 20)
        updated = update_user("charlie@example.com", age=21)
        self.assertEqual(updated["age"], 21)

    def test_delete_user(self):
        create_user("Dave", "dave@example.com", "pass", 35)
        result = delete_user("dave@example.com")
        self.assertTrue(result)
        self.assertNotIn("dave@example.com", users)

    def test_authenticate(self):
        create_user("Eve", "eve@example.com", "mypassword", 28)
        self.assertTrue(authenticate("eve@example.com", "mypassword"))
        self.assertFalse(authenticate("eve@example.com", "wrongpassword"))


if __name__ == "__main__":
    unittest.main()
