import json
import numpy as np
import tkinter as tk
from tkinter import messagebox, simpledialog

# Function to initialize movie data and bookings
def initialize_data():
    global movies, bookings
    
    # List of movies with details
    movies = [
        {
            "title": "Inception",
            "available_seats": np.array([10, 10, 10, 10, 10]),
            "show_times": ("10:00 AM", "01:00 PM", "04:00 PM", "07:00 PM", "10:00 PM")
        },
        {
            "title": "The Matrix",
            "available_seats": np.array([5, 5, 5, 5, 5]),
            "show_times": ("09:00 AM", "12:00 PM", "03:00 PM", "06:00 PM", "09:00 PM")
        },
        {
            "title": "Interstellar",
            "available_seats": np.array([10, 10, 10, 10, 10]),
            "show_times": ("11:00 AM", "02:00 PM", "05:00 PM", "08:00 PM", "11:00 PM")
        },
        {
            "title": "God Father",
            "available_seats": np.array([5, 5, 5, 5, 5]),
            "show_times": ("08:00 AM", "11:00 AM", "02:00 PM", "05:00 PM", "08:00 PM")
        },
        {
            "title": "The Lion King",
            "available_seats": np.array([10, 10, 10, 10, 10]),
            "show_times": ("10:30 AM", "01:30 PM", "04:30 PM", "07:30 PM", "10:30 PM")
        },
        {
            "title": "Pushpa 2",
            "available_seats": np.array([10, 10, 10, 10, 10]),
            "show_times": ("09:30 AM", "12:30 PM", "03:30 PM", "06:30 PM", "09:30 PM")
        },
    ]

    bookings = []

# Function to load bookings from a file
def load_bookings(filename):
    with open(filename, 'r') as file:
        return json.load(file)

# Function to save bookings to a file
def save_bookings(filename):
    with open(filename, 'w') as file:
        json.dump(bookings, file, indent=4)

# Function to display available movies and their show times in a message box
def display_movies():
    movies_info = "\nAvailable Movies and Show Times:\n"
    for index, movie in enumerate(movies, start=1):
        show_info = []
        for show_index, show_time in enumerate(movie['show_times']):
            seats = movie['available_seats'][show_index]
            if seats == 0:
                show_info.append(f"{show_time} (HOUSE FULL)")
            else:
                show_info.append(f"{show_time}")
        movies_info += f"{index}. {movie['title']} - Show Times: {', '.join(show_info)}\n"
    messagebox.showinfo("Movies", movies_info)

# Function to book a movie ticket
def book_ticket():
    display_movies()
    movie_choice = simpledialog.askinteger("Input", "Enter the number of the movie you want to book:")
    if movie_choice is None:
        return
    movie_choice -= 1

    if 0 <= movie_choice < len(movies):
        show_times = movies[movie_choice]['show_times']
        show_choice = simpledialog.askinteger("Input", f"Show Times for {movies[movie_choice]['title']}:\n" + "\n".join(f"{i + 1}. {t}" for i, t in enumerate(show_times)) + "\nEnter the number of the show time you want to book:")
        if show_choice is None:
            return
        show_choice -= 1

        if 0 <= show_choice < len(show_times):
            num_tickets = simpledialog.askinteger("Input", "Enter the number of tickets you want to book:")
            if num_tickets is None:
                return
            seats_left = movies[movie_choice]['available_seats'][show_choice]
            if seats_left == 0:
                messagebox.showinfo("Error", "HOUSE FULL")
                return
            if num_tickets > seats_left:
                messagebox.showinfo("Error", "INSUFFICIENT TICKETS")
                return

            name = simpledialog.askstring("Input", "Enter your name:")
            if name is None:
                return
            payment_method = simpledialog.askstring("Input", "Enter payment method (cash, card, scanner):").lower()
            if payment_method not in {"cash", "card", "scanner"}:
                messagebox.showinfo("Error", "Invalid payment method. Please enter 'cash', 'card', or 'scanner'.")
                return

            ticket_price = 170
            gst = 35
            total_price = (ticket_price + gst) * num_tickets
            messagebox.showinfo("Total Price", f"Total price to be paid: {total_price} Rupees")

            movies[movie_choice]['available_seats'][show_choice] -= num_tickets
            bookings.append({
                "name": name,
                "movie": movies[movie_choice]['title'],
                "show_time": show_times[show_choice],
                "num_tickets": num_tickets,
                "payment_method": payment_method,
                "total_price": total_price
            })

            messagebox.showinfo("Success", f"Ticket(s) booked for {name} to see {movies[movie_choice]['title']} at {show_times[show_choice]}")
            messagebox.showinfo("Payment method", f"Payment method: {payment_method}")
            messagebox.showinfo("Total price paid", f"Total price paid: {total_price} Rupees")
        else:
            messagebox.showinfo("Error", "Invalid show time choice. Please try again.")
    else:
        messagebox.showinfo("Error", "Invalid movie choice. Please try again.")

# Display bookings
def display_bookings():
    if bookings:
        bookings_info = "\nCurrent Bookings:\n"
        for booking in bookings:
            bookings_info += f"{booking['name']} booked {booking['num_tickets']} ticket(s) for {booking['movie']} at {booking['show_time']} (Paid via {booking['payment_method']}, Total: {booking['total_price']} Rupees)\n"
        messagebox.showinfo("Bookings", bookings_info)
    else:
        messagebox.showinfo("Bookings", "No bookings yet.")

# Main function to set up the GUI
def main():
    initialize_data()

    root = tk.Tk()
    root.title("Movie Ticket Booking System")
    root.geometry("400x300")

    # Create buttons
    btn_view_movies = tk.Button(root, text="View Movies", command=display_movies)
    btn_view_movies.pack(pady=10)

    btn_book_ticket = tk.Button(root, text="Book Ticket", command=book_ticket)
    btn_book_ticket.pack(pady=10)

    btn_view_bookings = tk.Button(root, text="View Bookings", command=display_bookings)
    btn_view_bookings.pack(pady=10)

    btn_save_exit = tk.Button(root, text="Save and Exit", command=lambda: [save_bookings('bookings.json'), root.quit()])
    btn_save_exit.pack(pady=10)

    root.mainloop()

# Entry point of the program
if __name__ == "__main__":
    main()