# Secure Password Generator (GUI)

A modern and user-friendly **Secure Password Generator** built using **Python and CustomTkinter**.  
The application allows users to generate strong, random passwords based on selected length and strength level, with a visual strength meter and copy-to-clipboard feature.

This project is developed as part of the **CODSOFT Python Programming Internship – Task 2**.

---

## Features

- 🔐 Generate **random and secure passwords**
- 📏 User-defined **password length**
- 💪 Three strength levels: **Weak, Medium, Strong**
- 📊 Animated **password strength meter**
- 🎨 Color-coded strength feedback
- 📋 One-click **copy to clipboard**
- 🖥️ Clean, modern **GUI using CustomTkinter**
- 🔒 Fully offline – **no data stored**

---

## How It Works

- **Weak**: Letters only  
- **Medium**: Letters + digits  
- **Strong**: Letters + digits + special characters  

The strength meter dynamically updates based on password length and selected strength.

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
      cd CODESOFT/Task_2
      
3.  Run the application:
      python pass.py
