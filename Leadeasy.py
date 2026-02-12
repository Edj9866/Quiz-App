from tkinter import *
from tkinter import ttk
import mysql.connector


def leadeasyp():
    def fetch_leaderboard(difficulty):
        try:
            # Establishing a connection to the database
            cnx = mysql.connector.connect(
                user='root',
                password='1234567890',
                host='localhost',
                database='account'
            )
            cursor = cnx.cursor()

            # Executing the SQL query to fetch leaderboard data based on difficulty
            cursor.execute(
                f"SELECT username, (q1 + q2 + q3 + q4 + q5) AS total_score FROM useracc ORDER BY total_score DESC LIMIT 10")
            rows = cursor.fetchall()

            # Closing the database connection
            cursor.close()
            cnx.close()

            # Returning fetched rows
            return rows
        except mysql.connector.Error as err:
            print(f"Error: {err}")
            return []

    # Function to populate the leaderboard in the Tkinter window based on difficulty level
    def show_leaderboard(difficulty):
        leaderboard = fetch_leaderboard(difficulty)

        # Clearing existing data in the treeview
        for item in leaderboard_tree.get_children():
            leaderboard_tree.delete(item)

        # Inserting new data into the treeview
        for idx, (nickname, total_score) in enumerate(leaderboard, start=1):
            leaderboard_tree.insert("", "end", values=(idx, nickname, total_score))

    def back():
        window.destroy()
        import leaderboard
        leaderboard.leaderboardp()

    window = Tk()
    window.title("Pearl of the Orient Quest: Exploring Philippines Hidden Gems")
    window.iconbitmap(r'C:\Users\Edjennelle Adriano\PycharmProjects\pythonProject\images\logo.ico')
    window.geometry("1440x1024+248+8")
    window.configure(bg="#ffffff")
    canvas = Canvas(
        window,
        bg="#ffffff",
        height=1024,
        width=1440,
        bd=0,
        highlightthickness=0,
        relief="ridge")
    canvas.place(x=0, y=0)

    background_img = PhotoImage(file="lead easy images/background.png")
    background = canvas.create_image(
        720.0, 512.0,
        image=background_img)

    img0 = PhotoImage(file="lead easy images/img0.png")
    b0 = Button(
        image=img0,
        borderwidth=0,
        highlightthickness=0,
        command=back,
        relief="flat",
        background="#7DC2F4")

    b0.place(
        x=24, y=18,
        width=83,
        height=70)

    columns = ('Rank', 'Username', 'Total Score')
    leaderboard_tree = ttk.Treeview(window, columns=columns, show='headings')
    leaderboard_tree.heading('Rank', text='Rank')
    leaderboard_tree.heading('Username', text='Username')
    leaderboard_tree.heading('Total Score', text='Total Score')
    leaderboard_tree.column('Total Score', anchor='center')
    leaderboard_tree.place(x=260, y=324, width=920, height=556)

    # Call show_leaderboard to populate the leaderboard immediately
    show_leaderboard("easy")

    refresh_btn_easy = Button(
        window,
        text="Refresh Easy Leaderboard",
        command=lambda: show_leaderboard("easy"),
        relief="flat",
        bg="#140B54",
        fg="white",
        activebackground="#140B54",
        cursor="hand2",
        font=("New Times Roman", 14))

    refresh_btn_easy.place(x=600, y=900, width=250, height=80)

    window.resizable(False, False)
    window.mainloop()


if __name__ == "__main__":
    leadeasyp()
