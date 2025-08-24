import requests
import tkinter as tk
from tkinter import messagebox

API_URL = "https://xyz.com/api/claims/"

def get_claim_details():
    claim_number = entry.get()
    if not claim_number:
        messagebox.showwarning("Input Error", "Please enter a claim number.")
        return
    try:
        response = requests.get(f"{API_URL}{claim_number}")
        response.raise_for_status()
        data = response.json()
        result_text.delete(1.0, tk.END)
        result_text.insert(tk.END, f"Claim Details:\n{data}")
    except requests.RequestException as e:
        messagebox.showerror("API Error", f"Failed to fetch claim details:\n{e}")

root = tk.Tk()
root.title("Claim Details Lookup")

tk.Label(root, text="Enter Claim Number:").pack(pady=5)
entry = tk.Entry(root)
entry.pack(pady=5)

tk.Button(root, text="Get Claim Details", command=get_claim_details).pack(pady=5)

result_text = tk.Text(root, height=10, width=50)
result_text.pack(pady=5)

root.mainloop()