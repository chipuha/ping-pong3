from customtkinter import *

class RegisterWindow(CTk):
    def __init__(self):
        super().__init__()
        self.title("Вхід до сервера")
        self.geometry("350x380")

        self.label = CTkLabel(self, text="Вхід в Ping Pong", font=('Arial', 24, 'bold'))
        self.label.pack(pady=30)

        self.name = CTkEntry(self, placeholder_text="Введіть ім'я", width=180)
        self.name.pack(pady=3)

        self.host = CTkEntry(self, placeholder_text="Введіть IP", width=180)
        self.host.pack(pady=3)
        self.port = CTkEntry(self, placeholder_text="Введіть Порт", width=180)
        self.port.pack(pady=3)

        self.btn_connect = CTkButton(self, text="Приєднатися", width=180)
        self.btn_connect.pack(pady=5)
        self.row = CTkFrame(self, fg_color="transparent")
        self.row.pack(pady=5)

        self.btn_save = CTkButton(self.row, text="Зберегти", width=145)
        self.btn_save.pack(side="left", padx=4)
        self.btn_menu = CTkButton(self.row, text="≡", width=30, command=self.open_servers)
        self.btn_menu.pack(side="left")

        self.btn_delete = CTkButton(self, text="Видалити", fg_color="red", width=180)
        self.btn_delete.pack(pady=6)

    def open_servers(self):
        self.win = CTkToplevel(self)
        self.win.title("Сервери")
        self.win.geometry("250x300")

app = RegisterWindow()
app.mainloop()