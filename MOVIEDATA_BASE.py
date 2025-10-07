import json

# Initialize movie data and bookings within the main function
def initialize_data():
    global movies, bookings
    
    movies = [
        {
            "title": "Inception",
            "available_seats": [10, 10, 10, 10, 10],
            "show_times": ["10:00 AM", "01:00 PM", "04:00 PM", "07:00 PM", "10:00 PM"]
        },
        {
            "title": "The Matrix",
            "available_seats": [5, 5, 5, 5, 5],
            "show_times": ["09:00 AM", "12:00 PM", "03:00 PM", "06:00 PM", "09:00 PM"]
        },
        {
            "title": "Interstellar",
            "available_seats": [10, 10, 10, 10, 10],
            "show_times": ["11:00 AM", "02:00 PM", "05:00 PM", "08:00 PM", "11:00 PM"]
        },
        {
            "title": "God Father",
            "available_seats": [5, 5, 5, 5, 5],
            "show_times": ["08:00 AM", "11:00 AM", "02:00 PM", "05:00 PM", "08:00 PM"]
        },
        {
            "title": "The Lion King",
            "available_seats": [10, 10, 10, 10, 10],
            "show_times": ["10:30 AM", "01:30 PM", "04:30 PM", "07:30 PM", "10:30 PM"]
        },
        {
            "title": "Pushpa 2",
            "available_seats": [10, 10, 10, 10, 10],
            "show_times": ["09:30 AM", "12:30 PM", "03:30 PM", "06:30 PM", "09:30 PM"]
        },
    ]

    bookings = []

# Load bookings from file
def load_bookings(filename):
    file = open(filename, 'r')
    data = json.load(file)
    file.close()
    return data

# Save bookings to file
def save_bookings(filename):
    file = open(filename, 'w')
    json.dump(bookings, file, indent=4)
    file.close()

# Display available movies and their show times
def display_movies():
    print("\nAvailable Movies and Show Times:")
    for index, movie in enumerate(movies, start=1):
        show_info = []
        for show_index, show_time in enumerate(movie['show_times']):
            seats = movie['available_seats'][show_index]
            if seats == 0:
                show_info.append(f"{show_time} (HOUSE FULL)")
            else:
                show_info.append(f"{show_time}")
        print(f"{index}. {movie['title']} - Show Times: {', '.join(show_info)}")

# Book a movie ticket
def book_ticket():
    display_movies()
    movie_choice = input("\nEnter the number of the movie you want to book: ")
    if movie_choice.isdigit():
        movie_choice = int(movie_choice) - 1
    else:
        print("Please select your choice correctly. Only numeric values are allowed.")
        return

    if 0 <= movie_choice < len(movies):
        print(f"Show Times for {movies[movie_choice]['title']}:")
        for show_index, show_time in enumerate(movies[movie_choice]['show_times'], start=1):
            seats = movies[movie_choice]['available_seats'][show_index - 1]
            if seats == 0:
                print(f"{show_index}. {show_time} (HOUSE FULL)")
            else:
                print(f"{show_index}. {show_time}")

        show_choice = input("Enter the number of the show time you want to book: ")
        if show_choice.isdigit():
            show_choice = int(show_choice) - 1
        else:
            print("Please select your choice correctly. Only numeric values are allowed.")
            return

        if 0 <= show_choice < len(movies[movie_choice]['show_times']):
            num_tickets = input("Enter the number of tickets you want to book: ")
            if num_tickets.isdigit():
                num_tickets = int(num_tickets)
            else:
                print("Please enter a valid number of tickets.")
                return

            seats_left = movies[movie_choice]['available_seats'][show_choice]
            if seats_left == 0:
                print("HOUSE FULL")
            elif seats_left > 0 and num_tickets > seats_left:
                print("INSUFFICIENT TICKETS")
            elif seats_left >= num_tickets:
                name = input("Enter your name: ")
                movies[movie_choice]['available_seats'][show_choice] -= num_tickets
                bookings.append({"name": name, "movie": movies[movie_choice]['title'], "show_time": movies[movie_choice]['show_times'][show_choice], "num_tickets": num_tickets})
                print(f"Ticket(s) booked for {name} to see {movies[movie_choice]['title']} at {movies[movie_choice]['show_times'][show_choice]}")
        else:
            print("Invalid show time choice. Please try again.")
    else:
        print("Invalid movie choice. Please try again.")

# Display bookings
def display_bookings():
    if bookings:
        print("\nCurrent Bookings:")
        for booking in bookings:
            print(f"{booking['name']} booked {booking['num_tickets']} ticket(s) for {booking['movie']} at {booking['show_time']}")
    else:
        print("No bookings yet.")

# Main menu
def menu():
    print("\nMovie Ticket Booking System")
    print("1. View Movies")
    print("2. Book Ticket")
    print("3. View Bookings")
    print("4. Save and Exit")
    choice = input("Enter your choice: ")
    if choice.isdigit():
        return int(choice)
    else:
        print("Please select your choice correctly. Only numeric values are allowed.")
        return None

# Main function
def main():
    initialize_data()
    
    while True:
        choice = menu()
        if choice is None:
            continue
        elif choice == 1:
            display_movies()
        elif choice == 2:
            book_ticket()
        elif choice == 3:
            display_bookings()
        elif choice == 4:
            save_bookings('bookings.json')
            print("Bookings saved. Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

# Entry point of the program
if __name__ == "__main__":
    main()