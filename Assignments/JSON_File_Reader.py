
# JSON File Reader

import json
from pathlib import Path


def read_json(filename):

    file_path = Path(__file__).parent / filename

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        print("\n====== JSON DATA ======")

        print(json.dumps(data, indent=4))

        print("\nJSON file loaded successfully!")

    except FileNotFoundError:
        print("Error: JSON file not found!")

    except json.JSONDecodeError as error:
        print("Error: Invalid JSON format!")
        print("Details:", error)

    except PermissionError:
        print("Error: Permission denied!")

    except OSError as error:
        print("File error:", error)


def main():
    print("====== JSON FILE READER ======")

    filename = input("Enter JSON file name: ").strip()

    if not filename:
        print("Please enter a file name.")
        return

    read_json(filename)


if __name__ == "__main__":
    main()
