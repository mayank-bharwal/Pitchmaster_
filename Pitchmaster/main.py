"""This is the front end of our program and the main file. It is responsible for our programs GUI and user input."""
from tkinter import messagebox, Image
import tkinter as tk
from PIL import Image, ImageTk
import customtkinter
import backend as bck
import pygame

LST: list  # global list of Player of Objects

# Initialize pygame mixer
pygame.mixer.init()

# Load and play background music
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.load("/Users/mayank/Personal_Projects/Pitchmaster-main/Pitchmaster/src/background_music.mp3")
pygame.mixer.music.play(-1)


class FirstWindow(tk.Tk):
    """Initial window of the application."""

    def __init__(self):
        super().__init__()
        self.title("Welcome to PitchMasters")
        self.geometry("1080x1080")

        # Open the image using PIL
        pil_image = Image.open("/Users/mayank/Personal_Projects/Pitchmaster-main/Pitchmaster/src/logo.png")

        # Convert the PIL image to a tkinter-compatible format
        self.logo = ImageTk.PhotoImage(pil_image)

        # Create label to display logo
        self.logo_label = tk.Label(self, image=self.logo, compound='center')
        self.logo_label.place(x=0, y=0, relwidth=1, relheight=1)

        # Create text label
        self.text_label = tk.Label(self, text="Click any key to start", font=("Helvetica", 40), fg='white', bd=4,
                                   relief='solid')
        self.text_label.place(relx=0.5, rely=1, anchor='s')

        # Bind key press event to the function start_next
        self.bind("<Key>", self.start_next)

    def start_next(self, event):  # does not run without event
        """Function to handle key press event."""
        # Close the current window
        self.destroy()


class ToplevelWindow(customtkinter.CTkToplevel):
    """Window displaying the selected team."""
    player_dic = {}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.geometry("550x550")
        self.title("PitchMaster-Team")
        self.resizable(False, False)

        # Create main frame
        self.main_frame = customtkinter.CTkFrame(self, width=100, corner_radius=1)
        self.main_frame.grid(row=0, column=0, sticky="nsew", padx=(10, 5), pady=10)
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_columnconfigure(1, weight=1)
        self.main_frame.grid_columnconfigure(2, weight=1)

        # Loop through players list and display their information
        global LST
        i = 50
        self.row = 1
        for player in LST:
            self.grid_rowconfigure(self.row, weight=1)  # Make row expandable
            player_info = f"{player.position}: {player.name}, {player.span}"
            label = customtkinter.CTkLabel(self.main_frame, text=player_info)
            label.grid(row=i, column=1, sticky="nsew", padx=0, pady=10)

            label = customtkinter.CTkLabel(self.main_frame, text=f"({self.row})    ")
            label.grid(row=i, column=0, sticky="nsew", padx=(10, 5), pady=10)

            self.player_dic[self.row] = player  # dictionary of players row number to player objects

            # Create a button next to each label
            button = customtkinter.CTkButton(self.main_frame, text="View Stats",
                                             command=lambda row=self.row: self.visualize(row))
            button.grid(row=i, column=2, sticky="nsew", padx=(10, 5), pady=10)
            self.row += 1
            i += 30

    def visualize(self, row):
        """Function to visualize player stats."""
        player = self.player_dic[row]
        player.visualize_stats()


class App(customtkinter.CTk):
    """Main application."""

    def __init__(self):
        super().__init__()

        self.title("PitchMaster")
        self.geometry("1080x1080")
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)

        self.toplevel_window = None

        # Create sidebar frames
        self.sidebar_frame = customtkinter.CTkFrame(self, width=100, corner_radius=1)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew", padx=(10, 5), pady=10)
        self.sidebar_frame2 = customtkinter.CTkFrame(self, width=100, corner_radius=1)
        self.sidebar_frame2.grid(row=0, column=1, sticky="nsew", padx=5, pady=10)
        self.sidebar_frame3 = customtkinter.CTkFrame(self, width=100, corner_radius=1)
        self.sidebar_frame3.grid(row=0, column=2, sticky="nsew", padx=(5, 10), pady=10)

        self.sidebar_frame.grid_columnconfigure(0, weight=1)
        self.sidebar_frame2.grid_columnconfigure(0, weight=1)
        self.sidebar_frame3.grid_columnconfigure(0, weight=1)

        self.grid_rowconfigure(0, weight=1)  # Make row 0 expandable
        self.grid_rowconfigure(1, weight=0)

        # Create button to make a team
        self.button = customtkinter.CTkButton(self, text="Make A Team", command=self.button_callback)
        self.button.grid(row=1, column=0, columnspan=3, padx=10, pady=10, sticky="ew")

        # Create option menus for selecting player attributes
        self.optionmenu_1 = customtkinter.CTkOptionMenu(self.sidebar_frame, dynamic_resizing=True,
                                                        values=["Low", "Medium", "High"])
        self.optionmenu_1.grid(row=2, column=0, padx=20, pady=(10, 5), sticky="nsew")

        self.optionmenu_1.grid(row=2, column=0, padx=20, pady=(10, 5), sticky="nsew")

        self.optionmenu_2 = customtkinter.CTkOptionMenu(self.sidebar_frame, dynamic_resizing=True,
                                                        values=["Low", "Medium", "High"])
        self.optionmenu_2.grid(row=4, column=0, padx=20, pady=(5, 10), sticky="nsew")

        self.optionmenu_3 = customtkinter.CTkOptionMenu(self.sidebar_frame, dynamic_resizing=True,
                                                        values=["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10",
                                                                "11"])
        self.optionmenu_3.grid(row=8, column=0, padx=20, pady=(10, 5), sticky="nsew")

        self.appearance_mode_label1 = customtkinter.CTkLabel(self.sidebar_frame, text="Choose Skill:", anchor="w")
        self.appearance_mode_label1.grid(row=1, column=0, padx=20, pady=(3, 0), sticky="nsew")

        self.appearance_mode_label2 = customtkinter.CTkLabel(self.sidebar_frame, text="Choose Consistency:", anchor="w")
        self.appearance_mode_label2.grid(row=3, column=0, padx=20, pady=(3, 0), sticky="nsew")

        self.appearance_mode_label3 = customtkinter.CTkLabel(self.sidebar_frame, text="Choose Number of Players:",
                                                             anchor="w")
        self.appearance_mode_label3.grid(row=7, column=0, padx=20, pady=(3, 0), sticky="nsew")

        self.logo_label1 = customtkinter.CTkLabel(self.sidebar_frame, text="Batsmen",
                                                  font=customtkinter.CTkFont(size=30, weight="bold"))
        self.logo_label1.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="nsew")

        self.optionmenu_4 = customtkinter.CTkOptionMenu(self.sidebar_frame2, dynamic_resizing=True,
                                                        values=["Low", "Medium", "High"])
        self.optionmenu_4.grid(row=2, column=0, padx=20, pady=(10, 5), sticky="nsew")

        self.optionmenu_5 = customtkinter.CTkOptionMenu(self.sidebar_frame2, dynamic_resizing=True,
                                                        values=["Low", "Medium", "High"])
        self.optionmenu_5.grid(row=4, column=0, padx=20, pady=(5, 10), sticky="nsew")

        self.optionmenu_6 = customtkinter.CTkOptionMenu(self.sidebar_frame2, dynamic_resizing=True,
                                                        values=["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10",
                                                                "11"])
        self.optionmenu_6.grid(row=8, column=0, padx=20, pady=(10, 5), sticky="nsew")

        self.appearance_mode_label4 = customtkinter.CTkLabel(self.sidebar_frame2, text="Choose Skill:", anchor="w")
        self.appearance_mode_label4.grid(row=1, column=0, padx=20, pady=(3, 0), sticky="nsew")

        self.appearance_mode_label5 = customtkinter.CTkLabel(self.sidebar_frame2, text="Choose Consistency:",
                                                             anchor="w")
        self.appearance_mode_label5.grid(row=3, column=0, padx=20, pady=(3, 0), sticky="nsew")

        self.appearance_mode_label6 = customtkinter.CTkLabel(self.sidebar_frame2, text="Choose Number of Players:",
                                                             anchor="w")
        self.appearance_mode_label6.grid(row=7, column=0, padx=20, pady=(3, 0), sticky="nsew")

        self.logo_label2 = customtkinter.CTkLabel(self.sidebar_frame2, text="Fielders",
                                                  font=customtkinter.CTkFont(size=30, weight="bold"))
        self.logo_label2.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="nsew")

        self.optionmenu_7 = customtkinter.CTkOptionMenu(self.sidebar_frame3, dynamic_resizing=True,
                                                        values=["Low", "Medium", "High"])
        self.optionmenu_7.grid(row=2, column=0, padx=20, pady=(10, 5), sticky="nsew")

        self.optionmenu_8 = customtkinter.CTkOptionMenu(self.sidebar_frame3, dynamic_resizing=True,
                                                        values=["Low", "Medium", "High"])
        self.optionmenu_8.grid(row=4, column=0, padx=20, pady=(5, 10), sticky="nsew")

        self.optionmenu_9 = customtkinter.CTkOptionMenu(self.sidebar_frame3, dynamic_resizing=True,
                                                        values=["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10",
                                                                "11"])
        self.optionmenu_9.grid(row=8, column=0, padx=20, pady=(10, 5), sticky="nsew")

        self.appearance_mode_label7 = customtkinter.CTkLabel(self.sidebar_frame3, text="Choose Skill:", anchor="w")
        self.appearance_mode_label7.grid(row=1, column=0, padx=20, pady=(3, 0), sticky="nsew")

        self.appearance_mode_label8 = customtkinter.CTkLabel(self.sidebar_frame3, text="Choose Consistency:",
                                                             anchor="w")
        self.appearance_mode_label8.grid(row=3, column=0, padx=20, pady=(3, 0), sticky="nsew")

        self.appearance_mode_label9 = customtkinter.CTkLabel(self.sidebar_frame3, text="Choose Number of Players:",
                                                             anchor="w")
        self.appearance_mode_label9.grid(row=7, column=0, padx=20, pady=(3, 0), sticky="nsew")

        self.logo_label3 = customtkinter.CTkLabel(self.sidebar_frame3, text="Bowlers",
                                                  font=customtkinter.CTkFont(size=30, weight="bold"))
        self.logo_label3.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="nsew")

    def button_callback(self):
        """Function to handle button click event."""
        # Get selected options
        skill_list = [self.optionmenu_1.get().lower(), self.optionmenu_4.get().lower(), self.optionmenu_7.get().lower()]
        consistency_list = [self.optionmenu_2.get().lower(), self.optionmenu_5.get().lower(),
                            self.optionmenu_8.get().lower()]
        number_list = [int(self.optionmenu_3.get()), int(self.optionmenu_6.get()), int(self.optionmenu_9.get())]

        # Validate selection
        if sum(number_list) != 11:
            messagebox.showerror("Error", "Please choose 11 players only")
        else:
            # Make team using backend function
            global LST
            LST = bck.make_team(skill_list, consistency_list, number_list)
            # Open the team window
            self.open_toplevel()

    def open_toplevel(self):
        """Function to open the team window."""
        if self.toplevel_window is None or not self.toplevel_window.winfo_exists():
            self.toplevel_window = ToplevelWindow(self)  # create window if its None or destroyed
        else:
            self.toplevel_window.focus()  # if window exists focus it


# Start the application
if __name__ == "__main__":
    first = FirstWindow()
    first.mainloop()
    app = App()
    app.mainloop()
    # Stop background music when application ends
    pygame.mixer.music.stop()
