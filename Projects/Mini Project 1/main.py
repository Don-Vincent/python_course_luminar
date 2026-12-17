# Hotel Room Booking System

class HotelManagement:

    def __init__(self):
        self.rooms = {
            101: {"type": "Standard", "price": 1000, "available": True},
            102: {"type": "Standard", "price": 1000, "available": True},
            103: {"type": "Deluxe", "price": 2000, "available": True},
            104: {"type": "Deluxe", "price": 2000, "available": True},
            105: {"type": "Premium", "price": 3500, "available": False},
            106: {"type": "Premium", "price": 3500, "available": False}
        }
        self.bookings = {
            # 1001: {
            # "customer": "Don",
            # "phone": "9876543210",
            # "room": 101,
            # "days": 3
            # }
        }
        self.bookingid = 1001

    def display_rooms(self):
        print(self.rooms)

    def book_room(self):
        name = input("Enter the customer name: ")
        phone = input("Enter the phone number: ")
        room_no = int(input("Enter the room number: "))
        if room_no not in self.rooms or self.rooms[room_no]["available"] == False:
            print("This room is not availlable.")
            return       
        days = int(input("Enter the number of days: "))
        if days > 0:
            self.bookings[self.bookingid] = {
                        "customer": name,
                        "phone": phone,
                        "room": room_no,
                        "days": days
                        }
            self.rooms[room_no]["available"] = False
            self.bookingid += 1
            print(f"Room booked successfully! Your booking ID is {self.bookingid}")
        else:
            print("Invalid Number of days.")
    def cancel_booking(self):
        book_id = int(input("Enter the booking ID: "))
        if book_id in self.bookings:
            room_num = self.bookings[book_id]["room"]
            self.rooms[room_num]["available"] = True
            self.bookings.pop(book_id)
            print("Booking cancellation Successfully.")
        else:
            print("Invalid boooking ID")
    def view_bookings(self):
        print(self.bookings)


    def search_booking(self):
        pass

    def calculate_bill(self):
        pass

    def room_statistics(self):
        pass

    def exit_system(self):
        pass