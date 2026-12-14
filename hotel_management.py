# HOTEL MANAGEMENT SYSTEM

class Room:

    def __init__(self, room_number, room_type, price):
        self.room_number = room_number
        self.room_type = room_type
        self.price = price
        self.is_booked = False


class Customer:

    def __init__(self, customer_id, name, age, phone, room, days):
        self.customer_id = customer_id
        self.name = name
        self.age = age
        self.phone = phone
        self.room = room
        self.days = days
        self.checked_in = False

    def calculate_bill(self):
        return self.room.price * self.days

    def display_details(self):

        print("\n---------- CUSTOMER DETAILS ----------")
        print("Customer ID:", self.customer_id)
        print("Customer Name:", self.name)
        print("Age:", self.age)
        print("Phone Number:", self.phone)
        print("Room Number:", self.room.room_number)
        print("Room Type:", self.room.room_type)
        print("Number of Days:", self.days)
        print("Check-In Status:", "Checked In" if self.checked_in else "Not Checked In")
        print("Bill Amount: Rs.", self.calculate_bill())
        print("---------------------------------------")


class HotelManagementSystem:

    def __init__(self):

        self.rooms = {
            101: Room(101, "Single", 1000),
            102: Room(102, "Single", 1000),
            201: Room(201, "Double", 2000),
            202: Room(202, "Double", 2000),
            301: Room(301, "Deluxe", 3000),
            302: Room(302, "Deluxe", 3000)
        }

        self.customers = {}
        self.next_customer_id = 1001

    # DISPLAY AVAILABLE ROOMS
    def view_rooms(self):

        print("\n---------- ROOM DETAILS ----------")

        for room in self.rooms.values():

            status = "Booked" if room.is_booked else "Available"

            print("Room Number:", room.room_number)
            print("Room Type:", room.room_type)
            print("Price Per Day: Rs.", room.price)
            print("Status:", status)
            print("----------------------------------")

    # BOOK A ROOM
    def book_room(self):

        print("\n---------- ROOM BOOKING ----------")

        self.view_rooms()

        try:
            room_number = int(input("Enter Room Number: "))

            if room_number not in self.rooms:
                print("Invalid room number!")
                return

            room = self.rooms[room_number]

            if room.is_booked:
                print("Sorry! This room is already booked.")
                return

            name = input("Enter Customer Name: ")

            age = int(input("Enter Customer Age: "))

            if age <= 0:
                print("Age must be greater than zero.")
                return

            phone = input("Enter Phone Number: ")

            days = int(input("Enter Number of Days: "))

            if days <= 0:
                print("Number of days must be greater than zero.")
                return

            customer_id = self.next_customer_id

            customer = Customer(
                customer_id, name, age, phone, room, days
            )

            self.customers[customer_id] = customer
            room.is_booked = True

            self.next_customer_id += 1

            print("\nRoom booked successfully!")
            print("Customer ID:", customer_id)
            print("Total Amount: Rs.", customer.calculate_bill())

        except ValueError:
            print("Please enter valid numerical details.")

    # VIEW ALL BOOKINGS
    def view_bookings(self):

        print("\n---------- ALL BOOKINGS ----------")

        if not self.customers:
            print("No bookings available.")
        else:
            for customer in self.customers.values():
                customer.display_details()

    # SEARCH CUSTOMER
    def search_customer(self):

        print("\n---------- SEARCH CUSTOMER ----------")

        try:
            customer_id = int(input("Enter Customer ID: "))

            if customer_id in self.customers:
                self.customers[customer_id].display_details()
            else:
                print("Customer not found!")

        except ValueError:
            print("Enter a valid Customer ID.")

    # CHECK IN
    def check_in(self):

        print("\n---------- CUSTOMER CHECK-IN ----------")

        try:
            customer_id = int(input("Enter Customer ID: "))

            if customer_id in self.customers:

                customer = self.customers[customer_id]

                if not customer.checked_in:
                    customer.checked_in = True
                    print("Customer checked in successfully!")
                else:
                    print("Customer has already checked in.")

            else:
                print("Customer not found!")

        except ValueError:
            print("Enter a valid Customer ID.")

    # CHECK OUT
    def check_out(self):

        print("\n---------- CUSTOMER CHECK-OUT ----------")

        try:
            customer_id = int(input("Enter Customer ID: "))

            if customer_id in self.customers:

                customer = self.customers[customer_id]

                if customer.checked_in:

                    customer.checked_in = False
                    customer.room.is_booked = False

                    print("Customer checked out successfully!")
                    print("Final Bill: Rs.", customer.calculate_bill())

                    del self.customers[customer_id]

                else:
                    print("Customer must check in before checking out.")

            else:
                print("Customer not found!")

        except ValueError:
            print("Enter a valid Customer ID.")

    # GENERATE BILL
    def generate_bill(self):

        print("\n---------- GENERATE BILL ----------")

        try:
            customer_id = int(input("Enter Customer ID: "))

            if customer_id in self.customers:

                customer = self.customers[customer_id]

                total = customer.calculate_bill()

                print("\n========== HOTEL BILL ==========")
                print("Customer Name:", customer.name)
                print("Customer ID:", customer.customer_id)
                print("Room Number:", customer.room.room_number)
                print("Room Type:", customer.room.room_type)
                print("Number of Days:", customer.days)
                print("Price Per Day: Rs.", customer.room.price)
                print("--------------------------------")
                print("Total Bill: Rs.", total)
                print("================================")

            else:
                print("Customer not found!")

        except ValueError:
            print("Enter a valid Customer ID.")

    # CANCEL BOOKING
    def cancel_booking(self):

        print("\n---------- CANCEL BOOKING ----------")

        try:
            customer_id = int(input("Enter Customer ID: "))

            if customer_id in self.customers:

                customer = self.customers[customer_id]

                if customer.checked_in:
                    print("Cannot cancel. Customer has already checked in.")
                    return

                confirm = input("Confirm cancellation? (yes/no): ").lower()

                if confirm == "yes":

                    customer.room.is_booked = False

                    del self.customers[customer_id]

                    print("Booking cancelled successfully!")

                else:
                    print("Cancellation stopped.")

            else:
                print("Customer not found!")

        except ValueError:
            print("Enter a valid Customer ID.")

    # MAIN MENU
    def main_menu(self):

        while True:

            print("\n================================")
            print("       HOTEL MANAGEMENT SYSTEM")
            print("================================")
            print("1. Book a Room")
            print("2. View All Bookings")
            print("3. Search Customer Booking")
            print("4. Check-In")
            print("5. Check-Out")
            print("6. Generate Bill")
            print("7. Cancel Booking")
            print("8. Exit")
            print("================================")

            choice = input("Enter Your Choice: ")

            if choice == "1":
                self.book_room()

            elif choice == "2":
                self.view_bookings()

            elif choice == "3":
                self.search_customer()

            elif choice == "4":
                self.check_in()

            elif choice == "5":
                self.check_out()

            elif choice == "6":
                self.generate_bill()

            elif choice == "7":
                self.cancel_booking()

            elif choice == "8":
                print("\nThank you for visiting our hotel!")
                print("Exiting application...")
                break

            else:
                print("Invalid choice! Please try again.")


# CREATE OBJECT AND START APPLICATION

hotel = HotelManagementSystem()

hotel.main_menu()
