
class Bus:
    def __init__(self, rows=10, seats_per_row=4):
        self.total_seats = rows * seats_per_row
        self.seats_per_row = seats_per_row
        # Dictionary to track seats: True = Available, False = Booked
        self.seats = {i: True for i in range(1, self.total_seats + 1)}

    def display_layout(self):
        print("\n" + "= " *30)
        print("       BUS SEAT LAYOUT")
        print("= " *30)

        for i in range(1, self.total_seats + 1):
            # 'O' for Open, 'X' for Booked
            status = "O" if self.seats[i] else "X"

            # Formatting to keep the grid aligned
            print(f"[{i:02d}:{status}]", end="  ")

            # Create an aisle in the middle of the row
            if i % self.seats_per_row == self.seats_per_row // 2:
                print("||", end="  ")

                # Drop to a new line at the end of a row
            elif i % self.seats_per_row == 0:
                print()

        print("\nKey: [O] = Available | [X] = Booked")
        print("= " *30 + "\n")

    def book_seat(self, seat_num):
        if seat_num not in self.seats:
            print("Invalid seat number. Please choose a valid seat on the layout.")
            return

        if self.seats[seat_num]:
            self.seats[seat_num] = False
            print(f"Success! Seat {seat_num} is now booked.")
        else:
            print(f"Sorry, seat {seat_num} is already taken.")

    def cancel_booking(self, seat_num):
        if seat_num not in self.seats:
            print("Invalid seat number.")
            return

        if not self.seats[seat_num]:
            self.seats[seat_num] = True
            print(f"Success! Booking for seat {seat_num} has been cancelled.")
        else:
            print(f"Seat {seat_num} is not currently booked, so it cannot be cancelled.")

def main():
    # Initialize a bus with 40 seats
    my_bus = Bus()

    while True:
        print("\n--- MAIN MENU ---")
        print("1. View Seat Layout")
        print("2. Book a Seat")
        print("3. Cancel a Booking")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            my_bus.display_layout()

        elif choice == '2':
            try:
                seat_to_book = int(input("Enter the seat number you want to book: "))
                my_bus.book_seat(seat_to_book)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == '3':
            try:
                seat_to_cancel = int(input("Enter the seat number to cancel: "))
                my_bus.cancel_booking(seat_to_cancel)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == '4':
            print("Exiting the app. Safe travels!")
            break

        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()