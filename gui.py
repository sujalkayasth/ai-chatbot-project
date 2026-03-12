import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

import chart
import chatbot


def send_message():

    msg = entry.get()

    print("User typed:", msg)   # debug ke liye

    response = chatbot.chatbot_response(msg)

    print("Chatbot response:", response)


    if "sales" in response:

        numbers = response.split()

        data = []

        for num in numbers:

            if num.isdigit():

                data.append(int(num))


        print("Data:", data)


        if len(data) == 0:

            messagebox.showerror("Error", "No numbers found")

            return


        file = chart.create_chart(data)

        show_chart(file)

    else:

        messagebox.showinfo("Chatbot", response)



def show_chart(file):

    img = Image.open(file)

    img = img.resize((400,300))

    img_tk = ImageTk.PhotoImage(img)

    panel.config(image=img_tk)

    panel.image = img_tk



# GUI

root = tk.Tk()

root.title("AI Chart Chatbot")

root.geometry("500x500")


entry = tk.Entry(root, width=30, font=("Arial", 14))

entry.pack(pady=10)


btn = tk.Button(root, text="Send", command=send_message)

btn.pack(pady=10)


panel = tk.Label(root)

panel.pack()


root.mainloop()