from tkinter import *
window=Tk()
window.title("event handler")
window.geometry("100x100")
def handle_keypress(event):
    """print the character associated with the key pressed """
    print(event.char)
    window.bind("<Key>", handle_keypress)
    def handle_click(event):
        print("\nThe button was clicked! ")
    Button = Button(text = "Click Me")
    Button.pack()
    Button.bind("<Button-1>", handle_click)
window.mainloop()