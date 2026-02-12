from tkinter import *

def creditsp():

    def btn_clicked():
        print("Button Clicked")

    def back():
        window.destroy()
        import settings
        settings.setp()

    window = Tk()

    window.title("Pearl of the Orient Quest: Exploring Philippines Hidden Gems")
    window.iconbitmap(r'C:\Users\Edjennelle Adriano\PycharmProjects\pythonProject\images\logo.ico')

    window.geometry("1440x1024+248+8")
    window.configure(bg = "#ffffff")
    canvas = Canvas(
        window,
        bg = "#ffffff",
        height = 1024,
        width = 1440,
        bd = 0,
        highlightthickness = 0,
        relief = "ridge")
    canvas.place(x = 0, y = 0)

    background_img = PhotoImage(file = f"credits images/background.png")
    background = canvas.create_image(
        719.0, 512.0,
        image=background_img)

    img0 = PhotoImage(file = f"credits images/img0.png")
    b0 = Button(
        image = img0,
        borderwidth = 0,
        highlightthickness = 0,
        command = back,
        relief = "flat",
        background="#7DC2F4")

    b0.place(
        x = 24, y = 18,
        width = 83,
        height = 70)

    window.resizable(False, False)
    window.mainloop()
