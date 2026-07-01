import tkinter as tk
from tkinter import filedialog, messagebox


class TextLoggerGUI:

    def __init__(self):

        self.filename = ""

        self.root = tk.Tk()
        self.root.title("Text Logger")
        self.root.geometry("700x450")
        self.root.configure(bg="#1e1e1e")


        # Text Area
        self.textbox = tk.Text(
            self.root,
            height=15,
            width=70,
            bg="#111111",
            fg="white",
            insertbackground="white",
            font=("Arial",12)
        )

        self.textbox.pack(
            padx=15,
            pady=15,
            fill="both",
            expand=True
        )


        # Status
        self.status_label = tk.Label(
            self.root,
            text="Logging Stopped",
            fg="red",
            bg="#1e1e1e",
            font=("Arial",12,"bold")
        )

        self.status_label.pack()



        # Buttons Frame
        button_frame = tk.Frame(
            self.root,
            bg="#1e1e1e"
        )

        button_frame.pack(pady=10)



        # Start Button
        self.start_button = tk.Button(
            button_frame,
            text="Start Logging",
            width=15,
            bg="#4caf50",
            fg="white",
            command=self.start_logging
        )

        self.start_button.grid(
            row=0,
            column=0,
            padx=5
        )



        # Stop Button
        self.stop_button = tk.Button(
            button_frame,
            text="Stop Logging",
            width=15,
            bg="#f44336",
            fg="white",
            state="disabled",
            command=self.stop_logging
        )

        self.stop_button.grid(
            row=0,
            column=1,
            padx=5
        )



        # Clear Button
        self.clear_button = tk.Button(
            button_frame,
            text="Clear Logs",
            width=15,
            bg="#ff9800",
            fg="white",
            command=self.clear_logs
        )

        self.clear_button.grid(
            row=0,
            column=2,
            padx=5
        )



        # Choose File Button
        self.file_button = tk.Button(
            button_frame,
            text="Choose File",
            width=15,
            bg="#2196f3",
            fg="white",
            command=self.choose_file
        )

        self.file_button.grid(
            row=0,
            column=3,
            padx=5
        )



        # Save Button
        self.save_button = tk.Button(
            button_frame,
            text="Save Logs",
            width=15,
            command=self.save_logs
        )

        self.save_button.grid(
            row=0,
            column=4,
            padx=5
        )



    def start_logging(self):

        self.start_button.config(
            state="disabled"
        )

        self.stop_button.config(
            state="normal"
        )


        self.status_label.config(
            text="Logging Started",
            fg="green"
        )



    def stop_logging(self):

        self.start_button.config(
            state="normal"
        )

        self.stop_button.config(
            state="disabled"
        )


        self.status_label.config(
            text="Logging Stopped",
            fg="red"
        )



    def clear_logs(self):

        self.textbox.delete(
            "1.0",
            tk.END
        )



    def choose_file(self):

        self.filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[
                ("Text Files","*.txt")
            ]
        )


        if self.filename:

            messagebox.showinfo(
                "File Selected",
                "File selected successfully"
            )



    def save_logs(self):

        if self.filename == "":

            messagebox.showwarning(
                "No File",
                "Please choose a file first"
            )

            return


        data = self.textbox.get(
            "1.0",
            tk.END
        )


        with open(
            self.filename,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(data)



        messagebox.showinfo(
            "Saved",
            "Logs saved successfully"
        )



    def run(self):

        self.root.mainloop()



if __name__ == "__main__":

    app = TextLoggerGUI()
    app.run()