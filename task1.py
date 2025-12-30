try:
    with open("sample.txt", "rt") as file:
        line1 = file.readline()
        line2 = file.readline()
        print("Reading file content")
        print(f"Line1: {line1.strip("\n")}")
        print(f"Line2: {line2.strip("\n")}")
except FileNotFoundError:
    print("Error: The File 'sample.txt' not found")