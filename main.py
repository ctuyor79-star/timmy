"""
STUDENT HELPDESK TICKET MANAGEMENT SYSTEM
Python 3 - Data Structures and Algorithms Final Project

Data structures:
1. CircularQueue: bounded queue for pending tickets (FIFO).
2. TicketStack: bounded stack for undo history (LIFO).
3. LinkedList: stores every ticket record.
4. Python list: stores temporary search results.
"""

# -------------------- TICKET CLASS --------------------

class Ticket:
    """Stores the information for one helpdesk ticket."""

    def __init__(self, ticket_id, student_name, issue):
        self.ticket_id = ticket_id
        self.student_name = student_name
        self.issue = issue
        self.status = "Pending"

    def __str__(self):
        return (
            f"{self.ticket_id} | {self.student_name} | "
            f"{self.issue} | {self.status}"
        )


# -------------------- LINKED LIST --------------------

class Node:
    """One linked-list node containing a ticket and a next pointer."""

    def __init__(self, ticket):
        self.ticket = ticket
        self.next = None


class LinkedList:
    """Stores all tickets, including pending and resolved tickets."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, ticket):
        """Add a ticket at the end in O(1) time."""
        new_node = Node(ticket)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1

    def get_all(self):
        """Return all ticket objects in insertion order."""
        tickets = []
        current = self.head

        while current is not None:
            tickets.append(current.ticket)
            current = current.next

        return tickets

    def search(self, keyword):
        """Find tickets whose ID, name, or issue contains the keyword."""
        matches = []
        keyword = keyword.strip().lower()
        current = self.head

        while current is not None:
            ticket = current.ticket

            if (
                keyword in ticket.ticket_id.lower()
                or keyword in ticket.student_name.lower()
                or keyword in ticket.issue.lower()
            ):
                matches.append(ticket)

            current = current.next

        return matches


# -------------------- CIRCULAR QUEUE --------------------

class CircularQueue:
    """Fixed-capacity queue supporting O(1) enqueue, dequeue, and front insert."""

    def __init__(self, capacity):
        self.capacity = capacity
        self.items = [None] * capacity
        self.front = 0
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity

    def enqueue(self, ticket):
        """Insert a new ticket at the rear of the queue."""
        if self.is_full():
            return False

        rear = (self.front + self.size) % self.capacity
        self.items[rear] = ticket
        self.size += 1
        return True

    def dequeue(self):
        """Remove and return the oldest ticket at the front."""
        if self.is_empty():
            return None

        ticket = self.items[self.front]
        self.items[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return ticket

    def enqueue_front(self, ticket):
        """Restore an undone ticket at the front of the queue."""
        if self.is_full():
            return False

        self.front = (self.front - 1) % self.capacity
        self.items[self.front] = ticket
        self.size += 1
        return True

    def get_all(self):
        """Return queue contents from front to rear without removing them."""
        tickets = []

        for index in range(self.size):
            position = (self.front + index) % self.capacity
            tickets.append(self.items[position])

        return tickets


# -------------------- STACK --------------------

class TicketStack:
    """Fixed-capacity stack that stores recently resolved tickets."""

    def __init__(self, capacity):
        self.capacity = capacity
        self.items = [None] * capacity
        self.top = -1

    def is_empty(self):
        return self.top == -1

    def is_full(self):
        return self.top == self.capacity - 1

    def push(self, ticket):
        """Place a ticket on top of the undo stack."""
        if self.is_full():
            return False

        self.top += 1
        self.items[self.top] = ticket
        return True

    def pop(self):
        """Remove and return the most recently resolved ticket."""
        if self.is_empty():
            return None

        ticket = self.items[self.top]
        self.items[self.top] = None
        self.top -= 1
        return ticket

    def get_all(self):
        """Return stack contents from newest to oldest."""
        return [
            self.items[index]
            for index in range(self.top, -1, -1)
        ]


# -------------------- HELPDESK SYSTEM --------------------

class HelpdeskSystem:
    """Connects the data structures and performs helpdesk operations."""

    QUEUE_CAPACITY = 20
    STACK_CAPACITY = 20

    def __init__(self):
        self.records = LinkedList()
        self.pending = CircularQueue(self.QUEUE_CAPACITY)
        self.undo_history = TicketStack(self.STACK_CAPACITY)
        self.next_ticket_number = 1

    def add_ticket(self, student_name, issue):
        """Validate input and add a ticket to records and pending queue."""
        student_name = student_name.strip()
        issue = issue.strip()

        if not student_name or not issue:
            return False, "Invalid input: name and issue cannot be empty."

        if self.pending.is_full():
            return False, "Queue overflow: pending queue is full (20 tickets)."

        ticket_id = f"T{self.next_ticket_number:03d}"
        ticket = Ticket(ticket_id, student_name, issue)

        # Both operations are safe after checking that the queue is not full.
        self.records.append(ticket)
        self.pending.enqueue(ticket)
        self.next_ticket_number += 1

        return True, f"Ticket {ticket_id} created successfully."

    def resolve_next(self):
        """Resolve the oldest pending ticket and save it for undo."""
        if self.pending.is_empty():
            return False, "Queue underflow: there are no pending tickets."

        if self.undo_history.is_full():
            return False, "Stack overflow: undo history is full (20 entries)."

        ticket = self.pending.dequeue()
        ticket.status = "Resolved"
        self.undo_history.push(ticket)

        return True, f"Ticket {ticket.ticket_id} has been resolved."

    def undo_last_resolution(self):
        """Restore the most recently resolved ticket to the queue front."""
        if self.undo_history.is_empty():
            return False, "Stack underflow: there is no resolution to undo."

        if self.pending.is_full():
            return False, "Queue overflow: cannot restore because pending queue is full."

        ticket = self.undo_history.pop()
        ticket.status = "Pending"
        self.pending.enqueue_front(ticket)

        return True, f"Ticket {ticket.ticket_id} restored to Pending."

    def search_tickets(self, keyword):
        """Return matching tickets, or an error for an empty keyword."""
        if not keyword or not keyword.strip():
            return None, "Please enter a search term."

        matches = self.records.search(keyword)
        return matches, None

    def view_all_tickets(self):
        return self.records.get_all()

    def view_pending_tickets(self):
        return self.pending.get_all()

    def view_resolved_tickets(self):
        return [
            ticket for ticket in self.records.get_all()
            if ticket.status == "Resolved"
        ]


# -------------------- DISPLAY FUNCTIONS --------------------

def display_tickets(tickets, heading):
    print(f"\n--- {heading} ---")

    if not tickets:
        print("No tickets to display.")
        return

    print(f"{'ID':<8} {'STUDENT NAME':<22} {'ISSUE':<32} STATUS")
    print("-" * 82)

    for ticket in tickets:
        print(
            f"{ticket.ticket_id:<8} "
            f"{ticket.student_name[:21]:<22} "
            f"{ticket.issue[:31]:<32} "
            f"{ticket.status}"
        )


def read_non_empty(prompt):
    """Read text and reject blank input."""
    return input(prompt).strip()


def run_program():
    system = HelpdeskSystem()

    while True:
        print("\n" + "=" * 48)
        print("       STUDENT HELPDESK TICKET MANAGEMENT")
        print("=" * 48)
        print("[1] Add New Ticket")
        print("[2] Resolve Next Ticket")
        print("[3] Undo Last Resolution")
        print("[4] Search Ticket")
        print("[5] View All Tickets")
        print("[6] View Pending Tickets")
        print("[7] View Resolved Tickets")
        print("[0] Exit")
        print("-" * 48)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            name = read_non_empty("Enter student name: ")
            issue = read_non_empty("Enter issue description: ")
            success, message = system.add_ticket(name, issue)
            print(message)

        elif choice == "2":
            success, message = system.resolve_next()
            print(message)

        elif choice == "3":
            success, message = system.undo_last_resolution()
            print(message)

        elif choice == "4":
            keyword = read_non_empty("Enter ticket ID, student name, or issue: ")
            matches, error = system.search_tickets(keyword)

            if error:
                print(error)
            elif matches:
                display_tickets(matches, "SEARCH RESULTS")
            else:
                print("No matching tickets found.")

        elif choice == "5":
            display_tickets(system.view_all_tickets(), "ALL TICKETS")

        elif choice == "6":
            display_tickets(system.view_pending_tickets(), "PENDING TICKETS")

        elif choice == "7":
            display_tickets(system.view_resolved_tickets(), "RESOLVED TICKETS")

        elif choice == "0":
            print("Thank you for using the Student Helpdesk System. Goodbye!")
            break

        else:
            print("Invalid menu choice. Please select 0 to 7.")

        input("\nPress Enter to return to the menu...")


if __name__ == "__main__":
    try:
        run_program()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram closed safely.")
