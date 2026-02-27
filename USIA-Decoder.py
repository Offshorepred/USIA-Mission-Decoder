import tkinter as tk
from tkinter import messagebox

def calculate_base_percent():
    try:
        # Get inputs
        s_old = float(entry_old.get())
        s_new = float(entry_new.get())
        social_lvl = int(entry_social.get())
        fleet_size = int(entry_fleet.get())

        if s_old >= 10:
            messagebox.showerror("Error", "Old standing cannot be 10 or higher.")
            return

        # 1. Calculate the 'Effective Percentage' applied
        i_effective = (s_new - s_old) / (10 - s_old)

        # 2. Reverse the Social Skill and Fleet Split
        base_i = (i_effective * fleet_size) / (1 + (0.05 * social_lvl))

        # Output to the copyable fields
        result_text = f"{base_i * 100:.4f}%"
        decimal_text = f"{base_i:.8f}"

        # Update Read-Only Entry widgets
        update_readonly_entry(entry_result, result_text)
        update_readonly_entry(entry_decimal, decimal_text)

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")

def update_readonly_entry(entry_widget, text):
    """Helper to update a readonly entry field"""
    entry_widget.config(state='normal')
    entry_widget.delete(0, tk.END)
    entry_widget.insert(0, text)
    entry_widget.config(state='readonly')

def clear_data():
    """Resets all input and output fields"""
    entry_old.delete(0, tk.END)
    entry_new.delete(0, tk.END)
    # Keeping skills and fleet size defaults as they rarely change per session
    update_readonly_entry(entry_result, "--")
    update_readonly_entry(entry_decimal, "--")

def copy_decimal():
    """Directly copy the decimal to system clipboard"""
    val = entry_decimal.get()
    if val and val != "--":
        root.clipboard_clear()
        root.clipboard_append(val)
        messagebox.showinfo("Copied", f"Copied {val} to clipboard!")

# --- GUI Setup ---
root = tk.Tk()
root.title("EVE Standing Decoder v2")
root.geometry("400x520")
root.configure(bg="#121212") # Deeper dark background

# Styles
lbl_style = {"bg": "#121212", "fg": "#b0b0b0", "font": ("Segoe UI", 9)}
header_style = {"bg": "#121212", "fg": "#00d4ff", "font": ("Segoe UI", 10, "bold")}
input_style = {"bg": "#2a2a2a", "fg": "#ffffff", "insertbackground": "white", "relief": "flat", "font": ("Consolas", 10)}
# Output fields: White text on dark background
output_style = {
    "bg": "#1e1e1e", 
    "fg": "#ffffff", 
    "readonlybackground": "#1e1e1e", 
    "relief": "flat", 
    "justify": 'center', 
    "font": ("Consolas", 11)
}

# Input Fields
tk.Label(root, text="Base Standing BEFORE:", **header_style).pack(pady=(15, 0))
entry_old = tk.Entry(root, **input_style, justify='center')
entry_old.pack(pady=5)

tk.Label(root, text="Base Standing AFTER:", **header_style).pack(pady=(10, 0))
entry_new = tk.Entry(root, **input_style, justify='center')
entry_new.pack(pady=5)

tk.Label(root, text="Your Social Skill (0-5):", **header_style).pack(pady=(10, 0))
entry_social = tk.Entry(root, **input_style, width=5, justify='center')
entry_social.insert(0, "5")
entry_social.pack(pady=5)

tk.Label(root, text="Fleet Size:", **header_style).pack(pady=(10, 0))
entry_fleet = tk.Entry(root, **input_style, width=5, justify='center')
entry_fleet.insert(0, "1")
entry_fleet.pack(pady=5)

# Action Buttons
btn_frame = tk.Frame(root, bg="#121212")
btn_frame.pack(pady=20)

tk.Button(btn_frame, text="DECODE DNA", command=calculate_base_percent, 
          bg="#005f73", fg="white", font=("Segoe UI", 9, "bold"), width=12).pack(side=tk.LEFT, padx=5)

tk.Button(btn_frame, text="CLEAR DATA", command=clear_data, 
          bg="#ae2012", fg="white", font=("Segoe UI", 9, "bold"), width=12).pack(side=tk.LEFT, padx=5)

# Output Section (White text on Dark)
tk.Label(root, text="RESULTING BASE PERCENTAGE:", **lbl_style).pack()
entry_result = tk.Entry(root, **output_style)
entry_result.insert(0, "--")
entry_result.config(state='readonly')
entry_result.pack(pady=5)

tk.Label(root, text="DECIMAL FOR YOUR DATABASE:", **lbl_style).pack(pady=(10, 0))
entry_decimal = tk.Entry(root, **output_style)
entry_decimal.insert(0, "--")
entry_decimal.config(state='readonly')
entry_decimal.pack(pady=5)

tk.Button(root, text="Copy Decimal", command=copy_decimal, 
          bg="#333", fg="#00d4ff", font=("Arial", 8, "bold"), relief="flat").pack(pady=10)

root.mainloop()