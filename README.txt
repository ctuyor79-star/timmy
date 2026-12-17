STUDENT HELPDESK TICKET MANAGEMENT SYSTEM
Python-Based Data Structures and Algorithms Final Project

Student: Christian P. Tuyor
Section: BSIS-2C
Project Title: Student Helpdesk Ticket Management System
Python Version: Python 3.8 or newer

FILES
- main.py: Complete program, data structure classes, and menu.
- test_helpdesk.py: Automated tests for important operations and boundary cases.

REQUIREMENTS
- Python 3.8 or newer
- No external libraries are required.

HOW TO RUN
1. Extract Tuyor_FinalProject_Code.zip.
2. Open Command Prompt or Terminal.
3. Change directory to the extracted project folder.
4. Run: python main.py
   On some computers, use: python3 main.py

HOW TO RUN THE AUTOMATED TESTS
1. Open Command Prompt or Terminal in the project folder.
2. Run: python -m unittest -v test_helpdesk.py

MENU FEATURES
1. Add New Ticket
2. Resolve Next Ticket
3. Undo Last Resolution
4. Search Ticket
5. View All Tickets
6. View Pending Tickets
7. View Resolved Tickets
0. Exit

DATA STRUCTURES
- CircularQueue: maximum of 20 pending tickets; FIFO processing and front restoration.
- TicketStack: maximum of 20 resolved tickets; LIFO undo.
- LinkedList: stores all ticket records.
- Python list: stores search matches and temporary display results.

IMPORTANT NOTES
- Ticket records are stored in memory only and are cleared when the program exits.
- Ticket IDs increase sequentially during one program session.
- The program does not require internet access, a database, or external packages.
