# 🧾 Employee Payslip Management System

A simple command-line based Employee Payslip Management System built in Python. This was my internship project during the **1st Year of Polytechnic (Diploma)** — completed at MDSoftIndia Software Solution, Kota (July–August 2023).

---

## 📋 Table of Contents
- [About the Project](#about-the-project)
- [Features](#features)
- [Screenshots](#screenshots)
- [Requirements](#requirements)
- [How to Run](#how-to-run)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)

---

## 📌 About the Project

This is a terminal/console-based application that allows a user to manage employee records and their payslips. All data is saved locally using Python's built-in `pickle` module, so records persist even after the program is closed.

---

## ✨ Features

- ✅ Register a new employee (ID, Name, Salary)
- ✅ Generate payslip for an employee
- ✅ View list of all registered employees with their payslip details
- ✅ Update payslip amount for any employee
- ✅ Data is saved automatically to a local file (`all_data.pkl`) — no data lost on exit

---

## 📸 Screenshots

> **Registering employees & generating payslip:**

![Screenshot 1](screenshots/payslip1.png)

> **Listing employees & updating payslip:**

![Screenshot 2](screenshots/payslip2.png)

---

## ⚙️ Requirements

**No external libraries needed!**

This project uses only Python's built-in modules:

| Module   | Purpose                          | Built-in? |
|----------|----------------------------------|-----------|
| `pickle` | Save and load employee data      | ✅ Yes     |

You only need:
- **Python 3.x** installed on your system
- Download Python from: https://www.python.org/downloads/

---

## ▶️ How to Run

1. **Clone this repository**
   ```bash
   git clone https://github.com/your-username/employee-payslip-system.git
   cd employee-payslip-system
   ```

2. **Run the script**
   ```bash
   python project.py
   ```

3. **Follow the on-screen menu** to register employees, generate payslips, and more.

> ⚠️ No need to install anything extra — just Python 3 is enough!

---

## 🛠️ How It Works

When the program starts, it loads any previously saved employee data from `all_data.pkl`. You are then shown a menu with the following options:

```
Payslip Menu
1. Registered Employee   → Add a new employee with ID, name, and salary
2. Generate Payslip      → Assign a payslip amount to an employee by their ID
3. List of Employee      → Display all employees with their salary and payslip
4. Update Payslip        → Change the payslip amount of an existing employee
0. Exit                  → Save all data and exit the program
```

All changes are **automatically saved** to `all_data.pkl` after every operation using Python's `pickle` module.

---

## 📁 Project Structure

```
employee-payslip-system/
│
├── project.py         # Main Python script
├── all_data.pkl       # Auto-generated file to store employee data (created on first run)
├── screenshots/       # Folder containing output screenshots
│   ├── payslip1.png
│   └── payslip2.png
└── README.md          # This file
```

---

## 🧑‍💻 Author

**Herab Modi**
- 1st Year Diploma (Polytechnic) — Python Internship Project
- Internship at: MDSoftIndia Software Solution, Kota