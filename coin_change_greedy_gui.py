import tkinter as tk
from tkinter import messagebox

def coin_change_greedy():
    try:
        amount = int(entry_amount.get())
        coins = list(map(int, entry_coins.get().split(',')))
        coins.sort(reverse=True)

        result = {}
        total_coins = 0

        for coin in coins:
            if amount >= coin:
                count = amount // coin
                amount -= count * coin
                result[coin] = count
                total_coins += count

        output_text.delete(1.0, tk.END)
        output_text.insert(tk.END, "Hasil Coin Change (Greedy):\n\n")

        for coin, count in result.items():
            output_text.insert(tk.END, f"Koin {coin} : {count}\n")

        output_text.insert(tk.END, f"\nTotal koin: {total_coins}")

    except ValueError:
        messagebox.showerror("Error", "Input tidak valid!")

# Window utama
root = tk.Tk()
root.title("Coin Change - Greedy Algorithm")
root.geometry("400x400")

# Judul
tk.Label(root, text="COIN CHANGE (GREEDY)", font=("Arial", 14, "bold")).pack(pady=10)

# Input jumlah uang
tk.Label(root, text="Jumlah Uang:").pack()
entry_amount = tk.Entry(root)
entry_amount.pack()

# Input koin
tk.Label(root, text="Pecahan Koin (pisahkan dengan koma):").pack(pady=5)
entry_coins = tk.Entry(root)
entry_coins.pack()

# Tombol hitung
tk.Button(root, text="HITUNG", command=coin_change_greedy).pack(pady=10)

# Output
output_text = tk.Text(root, height=10)
output_text.pack(pady=5)

root.mainloop()
