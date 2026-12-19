from customtkinter import *
import socket
import threading

SERVER_HOST = "4.tcp.eu.ngrok.io"
SERVER_PORT = 13619
sock = socket.socket()

def show_text(text):
    my_nick = nick_entry.get().strip() or "guest"
    for line in text.split("\n"):
        if line.startswith(my_nick + ": "):
            nick_entry.after(0, show_message, line[len(my_nick) + 2:], True)
        else:
            nick_entry.after(0, show_message, line, False)

def listen_server():
    while True:
        data = sock.recv(1024)
        if not data:
            show_text("offline")
            break
        show_text(data.decode().strip())

def connect():
    try:
        sock.connect((SERVER_HOST, SERVER_PORT))
    except:
        show_text("please retry")
        return
    nick = nick_entry.get().strip() or "guest"
    sock.send((nick + "\n").encode())
    nick_entry.configure(state="disabled")
    login_btn.configure(state="disabled")
    threading.Thread(target=listen_server, daemon=True).start()

def send_message(event=None):
    text = message_entry.get().strip()
    if text:
        sock.send((text + "\n").encode())
        message_entry.delete(0, "end")

def show_message(text, mine):
   chat_box.tag_config("mine", justify="right")
   if mine:
       chat_box.insert("end", text + "\n", "mine")
   else:
       chat_box.insert("end", text + "\n")
   chat_box.see("end")

app = CTk()
app.geometry("480x560")
app.title("NIGHT CITY // OS_TERMINAL")
app.configure(fg_color="#050609")
set_appearance_mode("dark")

BG_DARK = "#080b10"
YELLOW = "#fcee0a"
RED = "#ff1744"
CYAN = "#00e5ff"
PURPLE = "#b026ff"

FONT_MAIN = ("Consolas", 13, "bold")
FONT_TEXT = ("Consolas", 12)

# HEADER
header = CTkFrame(
    app,
    fg_color="#101116",
    corner_radius=0,
    height=38
)
header.pack(fill="x", padx=10, pady=(10, 5))
header.pack_propagate(False)

CTkLabel(
    header,
    text="OS_TERMINAL",
    font=("Consolas", 19, "bold"),
    text_color=YELLOW
).pack(side="left", padx=10)

CTkLabel(
    header,
    text="//////",
    font=("Consolas", 17, "bold"),
    text_color=RED
).pack(side="left", padx=5)

# LOGIN
top_frame = CTkFrame(app, fg_color="transparent")
top_frame.pack(fill="x", padx=10, pady=5)

nick_entry = CTkEntry(
    top_frame,
    placeholder_text="> Enter your name",
    font=FONT_MAIN,
    fg_color=BG_DARK,
    text_color=YELLOW,
    placeholder_text_color="#77734b",
    border_color=YELLOW,
    border_width=2,
    corner_radius=0,
    height=38
)
nick_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))

login_btn = CTkButton(
    top_frame,
    text="[ LOG_IN ]",
    width=110,
    height=38,
    font=FONT_MAIN,
    fg_color=YELLOW,
    text_color="#090909",
    border_color=YELLOW,
    border_width=1,
    hover_color="#d1c800",
    corner_radius=0,
    command=connect
)
login_btn.pack(side="right")

# CHAT
chat_frame = CTkFrame(
    app,
    fg_color="#080b10",
    corner_radius=0,
    border_width=1,
    border_color=RED
)
chat_frame.pack(fill="both", expand=True, padx=10, pady=5)

chat_header = CTkFrame(
    chat_frame,
    fg_color="#141018",
    corner_radius=0,
    height=29
)
chat_header.pack(fill="x", padx=1, pady=1)
chat_header.pack_propagate(False)

CTkLabel(
    chat_header,
    text="// CHAT_LOG",
    font=("Consolas", 11, "bold"),
    text_color=RED
).pack(side="left", padx=10)

CTkLabel(
    chat_header,
    text="● ONLINE",
    font=("Consolas", 10, "bold"),
    text_color=YELLOW
).pack(side="right", padx=10)

chat_box = CTkTextbox(
    chat_frame,
    wrap="word",
    font=FONT_TEXT,
    fg_color="#080b10",
    text_color=YELLOW,
    border_width=0,
    corner_radius=0,
    scrollbar_button_color=YELLOW,
    scrollbar_button_hover_color=RED
)
chat_box.pack(fill="both", expand=True, padx=5, pady=(2, 5))

# DECORATIVE FOOTER
footer_line = CTkFrame(
    app,
    fg_color=RED,
    height=2,
    corner_radius=0
)
footer_line.pack(fill="x", padx=10, pady=(2, 4))

# MESSAGE PANEL
bottom_frame = CTkFrame(
    app,
    fg_color="transparent"
)
bottom_frame.pack(fill="x", padx=10, pady=(3, 11))

message_entry = CTkEntry(
    bottom_frame,
    placeholder_text="> Type message",
    font=FONT_MAIN,
    fg_color=BG_DARK,
    text_color="#ffffff",
    placeholder_text_color="#777777",
    border_color=YELLOW,
    border_width=2,
    corner_radius=0,
    height=40
)
message_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))

send_btn = CTkButton(
    bottom_frame,
    text="EXECUTE >",
    width=110,
    height=40,
    font=FONT_MAIN,
    fg_color=RED,
    text_color="#ffffff",
    border_color="#ff526f",
    border_width=1,
    hover_color="#a90028",
    corner_radius=0,
    command=send_message
)
send_btn.pack(side="right")

app.mainloop()
