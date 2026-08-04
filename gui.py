import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class VidGalaxyGUI(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Vid_Galaxy")
        self.geometry("800x500")

        self.mainloop()