"""Basic automated tests for the Student Helpdesk Ticket Management System."""

import unittest
from main import HelpdeskSystem, CircularQueue, TicketStack, Ticket


class HelpdeskTests(unittest.TestCase):

    def setUp(self):
        self.system = HelpdeskSystem()

    def test_add_ticket(self):
        ok, message = self.system.add_ticket("Ana", "Wi-Fi problem")
        self.assertTrue(ok)
        self.assertEqual(self.system.view_pending_tickets()[0].ticket_id, "T001")

    def test_reject_blank_name(self):
        ok, message = self.system.add_ticket("   ", "Wi-Fi problem")
        self.assertFalse(ok)
        self.assertEqual(len(self.system.view_all_tickets()), 0)

    def test_resolve_oldest_ticket_first(self):
        self.system.add_ticket("Ana", "Wi-Fi")
        self.system.add_ticket("Ben", "Password")
        self.system.resolve_next()
        self.assertEqual(self.system.view_pending_tickets()[0].student_name, "Ben")

    def test_undo_restores_ticket_to_front(self):
        self.system.add_ticket("Ana", "Wi-Fi")
        self.system.add_ticket("Ben", "Password")
        self.system.resolve_next()
        self.system.undo_last_resolution()
        self.assertEqual(
            self.system.view_pending_tickets()[0].student_name, "Ana"
        )
        self.assertEqual(
            self.system.view_pending_tickets()[0].status, "Pending"
        )

    def test_queue_underflow(self):
        ok, message = self.system.resolve_next()
        self.assertFalse(ok)
        self.assertIn("underflow", message.lower())

    def test_stack_underflow(self):
        ok, message = self.system.undo_last_resolution()
        self.assertFalse(ok)
        self.assertIn("underflow", message.lower())

    def test_queue_overflow(self):
        for number in range(20):
            self.system.add_ticket(f"Student {number}", "Computer issue")
        ok, message = self.system.add_ticket("Extra", "Extra issue")
        self.assertFalse(ok)
        self.assertIn("overflow", message.lower())
        self.assertEqual(len(self.system.view_pending_tickets()), 20)

    def test_search_by_issue(self):
        self.system.add_ticket("Ana", "Broken computer")
        matches, error = self.system.search_tickets("computer")
        self.assertIsNone(error)
        self.assertEqual(len(matches), 1)

    def test_empty_search(self):
        matches, error = self.system.search_tickets("   ")
        self.assertIsNone(matches)
        self.assertIsNotNone(error)

    def test_one_ticket_can_be_resolved_and_undone(self):
        self.system.add_ticket("Solo", "Cannot log in")
        self.system.resolve_next()
        self.system.undo_last_resolution()
        self.assertEqual(len(self.system.view_pending_tickets()), 1)
        self.assertEqual(self.system.view_all_tickets()[0].status, "Pending")


    def test_stack_overflow_prevents_another_resolution(self):
        for number in range(20):
            self.system.add_ticket(f"Student {number}", "Issue")
            ok, message = self.system.resolve_next()
            self.assertTrue(ok)
        self.system.add_ticket("Extra student", "Extra issue")
        ok, message = self.system.resolve_next()
        self.assertFalse(ok)
        self.assertIn("overflow", message.lower())
        self.assertEqual(len(self.system.view_pending_tickets()), 1)

    def test_undo_rejected_when_pending_queue_is_full(self):
        for number in range(20):
            self.system.add_ticket(f"Student {number}", "Issue")
        self.system.resolve_next()
        self.system.add_ticket("New student", "New issue")
        ok, message = self.system.undo_last_resolution()
        self.assertFalse(ok)
        self.assertIn("overflow", message.lower())
        self.assertEqual(len(self.system.view_pending_tickets()), 20)


if __name__ == "__main__":
    unittest.main(verbosity=2)
