
# ATM Simulation
A simple ATM Simulation project built using Python.This project simulates the basic operations of an ATM, including PIN validation, cash withdrawal, cash deposit, and balance inquiry. It uses Object-Oriented Programming and exception handling to keep the code organized and safe from invalid input.

## About the Project
This project was created as part of my Python learning journey. The goal was to apply OOP concepts and exception handling in a
real-world style program instead of only solving small exercises.

The program asks the user to enter a PIN, verifies it, and then shows a menu of ATM operations. The user can check their balance, deposit money, withdraw money, and exit the program.

## Features
- PIN validation before allowing access
- Balance inquiry
- Cash deposit with amount validation
- Cash withdrawal with sufficient-balance checking
- Menu-driven interface
- Input validation using exception handling
- Clean structure using classes and objects

## Concepts Used
- Classes and objects
- Constructors
- Instance methods and variables
- Encapsulation of account data
- Exception handling with try-except
- Custom exceptions for invalid operations
- Loops and conditional statements
- User input handling

## How It Works
1. The program starts and asks the user to enter a PIN.
2. If the PIN is correct, the ATM menu is displayed.
3. The user selects an operation: balance inquiry, deposit, withdrawal, or exit.
4. The program performs the selected operation and updates the balance.
5. Invalid input or invalid amounts are handled using exceptions.
6. The menu continues until the user chooses to exit.

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run the program:

    python atm_simulation.py

Depending on your installation, you may need to use:

    python3 atm_simulation.py

The program runs in the terminal and asks for input.


## Sample Usage
```text
Enter your PIN: ****
PIN verified successfully.

===== ATM MENU =====
1. Check Balance
2. Deposit Money
3. Withdraw Money
4. Exit
Enter your choice: 2
Enter amount to deposit: 1000
Amount deposited successfully.
Current balance: 6000
```

The output above is an example. The actual messages may differ
depending on the program.

## Error Handling

The program handles common errors such as:

- Incorrect PIN
- Invalid menu choice
- Non-numeric input
- Negative or zero deposit amount
- Withdrawal amount greater than the available balance

These cases are managed using try-except blocks and custom exceptions so the program does not crash.


## What I Learned
- How to design a program using classes and objects
- How to protect data using encapsulation
- How to handle invalid input using exception handling
- How to structure a menu-driven program
- How to write clean and readable Python code

