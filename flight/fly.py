import pickle
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(BASE_DIR, "flights.dat")

def load_data():
    if os.path.exists(FILENAME):
        with open(FILENAME, "rb") as f:
            return pickle.load(f)
    return []

def save_data(data):
    with open(FILENAME, "wb") as f:
        pickle.dump(data, f)

def add_booking():
    data = load_data()
    booking = {}
    booking["id"] = input("Enter Booking ID: ")
    booking["name"] = input("Enter Passenger Name: ")
    booking["flight"] = input("Enter Flight Number: ")
    booking["source"] = input("Enter Source: ")
    booking["destination"] = input("Enter Destination: ")
    booking["date"] = input("Enter Date (dd-mm-yyyy): ")
    data.append(booking)
    save_data(data)
    print("Booking Added Successfully!\n")

def view_bookings():
    data = load_data()
    if not data:
        print("No bookings found.\n")
    else:
        for b in data:
            print(b)

def search_booking():
    data = load_data()
    name = input("Enter passenger name to search: ")
    found = False
    for b in data:
        if b["name"].lower() == name.lower():
            print("Booking Found:", b)
            found = True
    if not found:
        print("No booking found with that name.\n")

def update_booking():
    data = load_data()
    bid = input("Enter Booking ID to update: ")
    for b in data:
        if b["id"] == bid:
            print("Current Booking:", b)
            b["name"] = input("Enter New Name: ")
            b["flight"] = input("Enter New Flight Number: ")
            b["source"] = input("Enter New Source: ")
            b["destination"] = input("Enter New Destination: ")
            b["date"] = input("Enter New Date (dd-mm-yyyy): ")
            save_data(data)
            print("Booking Updated!\n")
            return
    print("Booking ID not found.\n")

def delete_booking():
    data = load_data()
    bid = input("Enter Booking ID to delete: ")
    for b in data:
        if b["id"] == bid:
            data.remove(b)
            save_data(data)
            print("Booking Deleted!\n")
            return
    print("Booking ID not found.\n")

def main():
    while True:
        print("===== Flight Booking System =====")
        print("1. Add Booking")
        print("2. View All Bookings")
        print("3. Search Booking")
        print("4. Update Booking")
        print("5. Delete Booking")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_booking()
        elif choice == "2":
            view_bookings()
        elif choice == "3":
            search_booking()
        elif choice == "4":
            update_booking()
        elif choice == "5":
            delete_booking()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice! Try again.\n")

main()