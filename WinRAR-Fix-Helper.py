import os
import webbrowser

github = "https://github.com/nyomisellers/WinRAR-Archive-Fix-Helper-v2.0.1/releases"

while True:
    os.system("cls" if os.name == "nt" else "clear")

    print("==========================================")
    print("             MyProgram v1.0")
    print("==========================================\n")

    print("Welcome to MyProgram!\n")

    print("To use our program, you need to download")
    print("the latest .exe file from our GitHub.\n")

    print("Installation instructions:\n")

    print("  1. Press [1] to open our GitHub page.")
    print("  2. Scroll down to the Assets section.")
    print("  3. Download MyProgram.exe.")
    print("  4. Wait for the download to finish.")
    print("  5. Open your Downloads folder.")
    print("  6. Double-click MyProgram.exe to run it.\n")

    print("==========================================\n")

    print(" [1] Download Latest Release")
    print(" [0] Exit\n")

    choice = input("Select an option: ").strip()

    if choice == "1":
        print("\nOpening GitHub...")
        webbrowser.open(github)
        input("Press Enter to continue...")

    elif choice == "0":
        break

    else:
        input("\nInvalid option. Press Enter to try again...")
