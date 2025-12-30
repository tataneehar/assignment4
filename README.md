# Assignment 4 – Files, Exceptions, and Errors in Python

This repository contains Python programs developed for **Assignment 4 (Module 5)**.  
The purpose of this assignment is to understand **file handling**, **exception handling**, and **error management** in Python.

---

## Task 1: Read a File and Handle Errors

### Description
This program reads the contents of a text file named `sample.txt` and handles errors gracefully if the file does not exist.

### Functionality
- Attempts to open and read the file `sample.txt`.
- Reads and prints the file content **line by line**.
- Uses a `try-except` block to handle `FileNotFoundError`.
- Displays an appropriate error message if the file is missing.

### Sample Output

#### If the file exists:
Reading file content
Line1: This is sample text file
Line2: It contains multiple lines

#### If the file does not exist:
Error: The File 'sample.txt' not found

### Concepts Used
- File reading (`open`, `readline`)
- Exception handling (`try-except`)
- Error handling (`FileNotFoundError`)

---

## Task 2: Write and Append Data to a File

### Description
This program demonstrates writing data to a file, appending additional data, and then reading the final content.

### Functionality
- Takes user input and writes it to `output.txt`.
- Appends additional user input to the same file.
- Reads and displays the final content of the file.

### Sample Output
Enter the text to write to the file: Hello
Enter additional text to append: World
Final content of output.txt:
Hello
World

### Concepts Used
- File writing (`w` mode)
- File appending (`a` mode)
- File reading (`r` mode)
- User input and output

---

## Requirements
- Python 3.x

---

## How to Run the Programs
1. Clone the repository:https://github.com/tataneehar/assignment4.git
2. Open the project in any Python IDE or terminal.
3. Run the Python files


---

## Author
**Tata Neehar**

---

## License
This project is created for educational and academic purposes only.
