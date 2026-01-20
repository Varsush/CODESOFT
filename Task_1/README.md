# Contact Book Application (GUI)

A simple and user-friendly **Contact Book** application built using **Python and CustomTkinter**.  
The application allows users to add, view, update, and delete contacts, with all data stored persistently using a JSON file.

This project is developed as part of the **CODSOFT Python Programming Internship – Task 1**.

---

## Features

- 📒 Add new contacts with name, phone number, and email
- 📋 View all saved contacts
- 🔍 Select and view contact details
- ✏️ Update existing contact information
- 🗑️ Delete contacts with confirmation
- 💾 Persistent storage using **JSON**
- 🎨 Clean and modern **GUI using CustomTkinter**
- 🔒 Fully offline – data stored locally

---

## How It Works

- Contact details are stored in a `contacts.json` file
- The file loads automatically when the app starts
- Any add, update, or delete action updates the JSON file instantly
- Data remains saved even after closing the application

---

## How to Run the Project

### Prerequisites
- Python 3.x installed
- `customtkinter` library installed

Install CustomTkinter if not already installed:
```bash
pip install customtkinter

Steps
1.  Clone the repository:
     git clone <your-github-repository-link>

2.  Navigate to the project folder:
     cd CODESOFT/Task_1
  
3.  Run the application:
     python contact_gui.py