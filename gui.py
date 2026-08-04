import customtkinter as ctk
from tkinter import filedialog
from downloader import VideoDownloader

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class VidGalaxyGUI(ctk.CTk):

    def __init__(self):
        super().__init__()

        # ---------------- Window ---------------- #
        self.title("Vid_Galaxy")
        self.geometry("900x650")
        self.resizable(False, False)

        self.download_path = ""

        self.downloader = VideoDownloader()

        self.create_widgets()

    def start_download(self):

        url = self.url_entry.get()
        quality = self.quality_menu.get()
        folder = self.download_path

        if not url:
            self.status.configure(text="Please enter a URL.")
            return

        if not folder:
            self.status.configure(text="Please select a download folder.")
            return

        self.status.configure(text="Downloading...")

        try:
            self.downloader.download(
                url,
                folder,
                quality
            )

            self.progress.set(1)
            self.status.configure(text="Download Completed!")

        except Exception as e:
            self.status.configure(text=f"Error: {e}")

    def browse_folder(self):
        folder = filedialog.askdirectory()

        if folder:
            self.download_path = folder
            self.path_label.configure(text=folder)

    def create_widgets(self):

        # ================= Title ================= #

        title = ctk.CTkLabel(
            self,
            text="🎥 Vid_Galaxy",
            font=("Segoe UI", 30, "bold")
        )
        title.pack(pady=(25, 10))

        subtitle = ctk.CTkLabel(
            self,
            text="Download videos from supported websites",
            font=("Segoe UI", 15)
        )
        subtitle.pack(pady=(0, 20))

        # ================= URL ================= #

        url_label = ctk.CTkLabel(
            self,
            text="Video URL"
        )

        url_label.pack(anchor="w", padx=40)

        self.url_entry = ctk.CTkEntry(
            self,
            width=800,
            height=40,
            placeholder_text="Paste video URL here..."
        )

        self.url_entry.pack(pady=8)

        # ================= Quality ================= #

        quality_label = ctk.CTkLabel(
            self,
            text="Video Quality"
        )

        quality_label.pack(anchor="w", padx=40, pady=(15, 0))

        self.quality_menu = ctk.CTkOptionMenu(
            self,
            values=[
                "Best",
                "1080p",
                "720p",
                "480p",
                "MP3 Audio"
            ],
            width=200
        )

        self.quality_menu.set("Best")

        self.quality_menu.pack(anchor="w", padx=40, pady=8)

        # ================= Download Folder ================= #

        folder_label = ctk.CTkLabel(
            self,
            text="Download Folder"
        )

        folder_label.pack(anchor="w", padx=40, pady=(15, 0))

        frame = ctk.CTkFrame(self)

        frame.pack(fill="x", padx=40)

        self.path_label = ctk.CTkLabel(
            frame,
            text="No folder selected",
            anchor="w"
        )

        self.path_label.pack(side="left", padx=15)

        browse_btn = ctk.CTkButton(
            frame,
            text="Browse",
            command=self.browse_folder,
            width=120
        )

        browse_btn.pack(side="right", padx=10, pady=10)

        # ================= Download Button ================= #

        self.download_btn = ctk.CTkButton(
    self,
    text="⬇ Download",
    width=250,
    height=45,
    command=self.start_download
)

        self.download_btn.pack(pady=30)

        # ================= Progress ================= #

        progress_label = ctk.CTkLabel(
            self,
            text="Download Progress"
        )

        progress_label.pack()

        self.progress = ctk.CTkProgressBar(
            self,
            width=700
        )

        self.progress.set(0)

        self.progress.pack(pady=10)

        # ================= Status ================= #

        self.status = ctk.CTkLabel(
            self,
            text="Status : Waiting...",
            font=("Segoe UI", 14)
        )

        self.status.pack(pady=10)