# ================================
#   PATIENT CHECK-IN SYSTEM
# ================================

import time

queue = []            # Stores patient data
queue_number = 1      # Auto-increment queue number


# --------------------------------
# STAFF / NURSE FUNCTIONS
# --------------------------------
def staff_menu():
    global queue_number

    while True:
        print("\n===== CLINIC STAFF / NURSE =====")
        print("1. Register patient")
        print("2. Go back")
        choice = input("Choose option: ")

        if choice == "1":
            name = input("Enter patient name: ")
            concern = input("Enter patient concern: ")

            patient = {
                "queue_no": queue_number,
                "name": name,
                "concern": concern,
                "time": time.strftime("%I:%M %p")
            }

            queue.append(patient)
            print(f"\n✅ Patient added successfully!")
            print(f"Queue Number: {queue_number}")

            queue_number += 1

        elif choice == "2":
            break
        else:
            print("Invalid option. Try again.")


# --------------------------------
# DOCTOR FUNCTIONS
# --------------------------------
def doctor_menu():
    while True:
        print("\n===== DOCTOR / MEDICAL OFFICER =====")
        print("1. View queue list")
        print("2. Call next patient")
        print("3. Go back")
        choice = input("Choose option: ")

        if choice == "1":
            if not queue:
                print("\nNo patients in queue.")
            else:
                print("\n--- CURRENT QUEUE ---")
                for p in queue:
                    print(f"#{p['queue_no']} - {p['name']} ({p['concern']}) at {p['time']}")

        elif choice == "2":
            if not queue:
                print("\nNo patients to call.")
            else:
                next_patient = queue.pop(0)
                print("\n📢 NOW CALLING PATIENT:")
                print(f"Queue #{next_patient['queue_no']} - {next_patient['name']}")
                print(f"Concern: {next_patient['concern']}")
                print(f"Check-in time: {next_patient['time']}")

        elif choice == "3":
            break
        else:
            print("Invalid option. Try again.")


# --------------------------------
# MAIN SYSTEM MENU
# --------------------------------
def main_system():
    while True:
        print("\n===============================")
        print("     PATIENT CHECK-IN SYSTEM   ")
        print("===============================")
        print("1. Clinic Staff / Nurse")
        print("2. Doctor / Medical Officer")
        print("3. Exit System")

        choice = input("Choose option: ")

        if choice == "1":
            staff_menu()
        elif choice == "2":
            doctor_menu()
        elif choice == "3":
            print("\nSystem closed. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


# RUN PROGRAM
main_system()
