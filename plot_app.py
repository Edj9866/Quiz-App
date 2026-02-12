import mysql.connector
from tkinter import *
from tkinter import ttk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import matplotlib.pyplot as plt  # Add this import statement

def plotappp():

    def fetch_leaderboard_easy():
        try:
            cnx = mysql.connector.connect(
                user='root',
                password='1234567890',
                host='localhost',
                database='account'
            )
            cursor = cnx.cursor()
            cursor.execute("SELECT username, q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, q12, q13, q14, q15, q16, q17, q18, q19, q20 FROM useracc LIMIT 10")
            rows = cursor.fetchall()
            cursor.close()
            cnx.close()
            # Replace None values with 0
            rows = [[0 if val is None else val for val in row] for row in rows]
            return rows
        except mysql.connector.Error as err:
            print(f"Error: {err}")
            return []


    def calculate_score(answers):
        # Assuming each correct answer adds 1 point to the score
        return sum(1 for answer in answers if answer == 1)

    def create_plot_easy():
        leaderboard = fetch_leaderboard_easy()
        usernames = [row[0] if row[0] is not None else "" for row in leaderboard]
        num_users = len(usernames)

        fig = Figure(figsize=(12, 8), dpi=100)
        ax = fig.add_subplot(111)

        bar_width = 0.8 / 21  # Adjusted to leave space between bars
        num_questions = 20
        ind = np.arange(num_users)  # X-axis locations

        # Define a color map for questions
        colors = plt.cm.viridis(np.linspace(0, 1, num_questions))  # Adjust viridis to any colormap you like

        # Plot bars for each question with a different color
        for i in range(num_questions):
            ax.bar(ind + i * bar_width, [row[i+1] for row in leaderboard], bar_width, label=f'Q{i+1}', color=colors[i])

        ax.set_title('User Performance on Questions')
        ax.set_xlabel('Usernames')
        ax.set_ylabel('Scores')
        ax.set_xticks(ind + (num_questions / 2) * bar_width)  # Adjusted to center labels
        ax.set_xticklabels(usernames, rotation=45, ha='right')

        ax.legend()

        canvas = FigureCanvasTkAgg(fig, master=window)
        canvas.draw()
        canvas.get_tk_widget().place(x=158, y=305, width=1133, height=557)

    def btn_clicked():
        print("Button Clicked")

    def back():
        window.destroy()
        import login
        login.loginp()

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

    background_img = PhotoImage(file=f"matplotlib images/background.png")
    background = canvas.create_image(
        720.0, 515.5,
        image=background_img)

    img0 = PhotoImage(file=f"matplotlib images/img0.png")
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

    plot_btn = Button(
        window,
        text="Show Overall Plots",
        command=create_plot_easy,
        relief="flat",
        bg="#140B54",
        fg="white",
        activebackground="#140B54",
        cursor="hand2",
        font=("New times Roman",14)
    )
    plot_btn.place(x=600, y=900, width=250, height=80)

    window.resizable(False, False)
    window.mainloop()
