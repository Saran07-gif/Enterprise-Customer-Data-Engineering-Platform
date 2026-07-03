import os

while True:

    print("\n" + "=" * 60)
    print("ENTERPRISE CUSTOMER DATA ENGINEERING PLATFORM")
    print("=" * 60)

    print("1. Import Customer Data")
    print("2. Clean Customer Data")
    print("3. Customer Analysis")
    print("4. Generate Reports")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        os.system("py import_data.py")

    elif choice == "2":
        os.system("py data_cleaning.py")

    elif choice == "3":
        os.system("py customer_analysis.py")

    elif choice == "4":
        os.system("py reports.py")

    elif choice == "5":
        print("\nThank you for using the system.")
        break

    else:
        print("\nInvalid Choice! Please try again.")