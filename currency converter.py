import tkinter as tk
from tkinter import ttk, messagebox


exchange_rates = {
    "USD": 1.0,
    "INR": 83.0,
    "EUR": 0.92,
    "GBP": 0.79,
    "JPY": 146.0,
    "AUD": 1.52,
    "CAD": 1.36
}


def convert_currency():
    try:
        amount = float(entry_amount.get())
        from_currency = combo_from.get()
        to_currency = combo_to.get()

        if from_currency not in exchange_rates or to_currency not in exchange_rates:
            messagebox.showerror("Error", "Currency not available!")
            return

        
        usd_amount = amount / exchange_rates[from_currency]
        converted_amount = usd_amount * exchange_rates[to_currency]

        label_result.config(text=f"{amount} {from_currency} = {converted_amount:.2f} {to_currency}")

    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid number.")


root = tk.Tk()
root.title("Currency Converter")
root.geometry("400x300")
root.resizable(False, False)


title = tk.Label(root, text=" Currency Converter", font=("Arial", 16, "bold"))
title.pack(pady=10)

frame_amount = tk.Frame(root)
frame_amount.pack(pady=5)
tk.Label(frame_amount, text="Amount: ").pack(side=tk.LEFT)
entry_amount = tk.Entry(frame_amount, width=15)
entry_amount.pack(side=tk.LEFT)


frame_currencies = tk.Frame(root)
frame_currencies.pack(pady=10)

currencies = list(exchange_rates.keys())

tk.Label(frame_currencies, text="From: ").pack(side=tk.LEFT, padx=5)
combo_from = ttk.Combobox(frame_currencies, values=currencies, width=8)
combo_from.current(0)
combo_from.pack(side=tk.LEFT)

tk.Label(frame_currencies, text="To: ").pack(side=tk.LEFT, padx=5)
combo_to = ttk.Combobox(frame_currencies, values=currencies, width=8)
combo_to.current(1)
combo_to.pack(side=tk.LEFT)


btn_convert = tk.Button(root, text="Convert", command=convert_currency, bg="lightblue")
btn_convert.pack(pady=10)


label_result = tk.Label(root, text="", font=("Arial", 14, "bold"), fg="green")
label_result.pack(pady=10)

root.mainloop()