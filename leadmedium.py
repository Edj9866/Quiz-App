from tkinter import *
from tkinter import Button, ttk
import mysql.connector


def leadmediump():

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
            if difficulty == "medium":
                cursor.execute(
                    f"SELECT username, (q6 + q7 + q8 + q9 + q10) AS total_score FROM useracc ORDER BY total_score DESC LIMIT 10")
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
            for idx, (username, total_score) in enumerate(leaderboard, start=1):
                tag = ""
                if idx == 1:
                    tag = "first"
                elif idx == len(leaderboard):
                    tag = "last"
                leaderboard_tree.insert("", "end", values=(idx, username, total_score), tags=(tag,))

            # Apply tag configurations
            leaderboard_tree.tag_configure('first', background='light green')
            leaderboard_tree.tag_configure('last', background='red')

    def btn_clicked():
        print("Button Clicked")

    def back():
        window.destroy()
        import leaderboard
        leaderboard.leaderboardp()

    window = Tk()
    window.title("Pearl of the Orient Quest: Exploring Philippines Hidden Gems")
    window.iconbitmap(r'C:\Users\Edjennelle Adriano\PycharmProjects\pythonProject\images\logo.ico')
    window.geometry("1440x1024+248+8")
    window.configure(bg="#ffffff")

    # Load the image before creating the canvas
    background_img = PhotoImage(file="lead medium images/background.png")

    canvas = Canvas(
        window,
        bg="#ffffff",
        height=1024,
        width=1440,
        bd=0,
        highlightthickness=0,
        relief="ridge")
    canvas.place(x=0, y=0)

    # Keep a reference to the image
    background = canvas.create_image(
        720.0, 512.0,
        image=background_img)

    img0 = PhotoImage(file="lead medium images/img0.png")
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
    style = ttk.Style()
    style.configure("Treeview.Heading", font=("Helvetica", 14, "bold"))
    style.configure("Treeview", font=("Helvetica", 12), rowheight=25)
    style.configure("Treeview.Cell", borderwidth=1, relief="solid")
    style.map("Treeview", background=[("selected", "lightblue")], foreground=[("selected", "black")])

    leaderboard_tree = ttk.Treeview(window, columns=columns, show='headings')
    leaderboard_tree.heading('Rank', text='Rank')
    leaderboard_tree.heading('Username', text='Username')
    leaderboard_tree.heading('Total Score', text='Total Score')
    leaderboard_tree.column('Total Score', anchor='center')
    leaderboard_tree.place(x=260, y=324, width=920, height=556)

    # Center align the text in all columns
    for col in columns:
        leaderboard_tree.heading(col, text=col, anchor='center')
        leaderboard_tree.column(col, anchor='center')

    # Apply row tags for styling
    leaderboard_tree.tag_configure('first', background='light green')
    leaderboard_tree.tag_configure('last', background='red')

    # Call show_leaderboard to populate the leaderboard immediately
    show_leaderboard("medium")

    refresh_btn_medium = Button(
        window,
        text="Refresh Medium Leaderboard",
        command=lambda: show_leaderboard("medium"),
        relief="flat",
        bg="#140B54",
        fg="white",
        activebackground="#140B54",
        cursor="hand2",
        font=("New Times Roman", 14))

    refresh_btn_medium.place(x=600, y=900, width=270, height=90)


    window.resizable(False, False)
    window.mainloop()


if __name__ == "__main__":
    leadmediump()
