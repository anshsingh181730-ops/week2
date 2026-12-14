
# Word Counter from Text File

from pathlib import Path


def count_words(filename):

    file_path = Path(__file__).parent / filename

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        words = content.split()
        lines = content.splitlines()
        characters = len(content)

        print("\n====== FILE STATISTICS ======")
        print("File Name:", filename)
        print("Total Words:", len(words))
        print("Total Lines:", len(lines))
        print("Total Characters:", characters)

    except FileNotFoundError:
        print("Error: Text file not found!")

    except PermissionError:
        print("Error: Permission denied!")

    except OSError as error:
        print("File error:", error)


def main():
    print("====== WORD COUNTER ======")

    filename = input("Enter text file name: ").strip()

    if not filename:
        print("Please enter a file name.")
        return

    count_words(filename)


if __name__ == "__main__":
    main()
