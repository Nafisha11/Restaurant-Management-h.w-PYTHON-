import tkinter as tk
from tkinter import ttk, messagebox
class RestaurantOrderManagement:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Management App")
        self.menu_items = {
            "FRIES MEAL": 2,
            "LUNCH MEAL": 2,
            "BURGER MEAL": 3,
            "PIZZA MEAL": 4,
            "CHEESE BURGER": 2.5,
            "DRINKS": 1
        }
        self.exchange_rate = 122.2
        self.setup_background(root)
        frame = ttk.Frame(root)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        ttk.Label(frame, text="Restaurant Order Management", font=("Arial", 20, "bold")).grid(row=0, columnspan=3, padx=10, pady=10)
        self.menu_labels = {}
        self.menu_quantities = {}
        for i, (item, price) in enumerate(self.menu_items.items(), start=1):
            label = ttk.Label(frame, text=f"{item} (${'{:.2f}'.format(price)}):", font=("Arial", 12))
            label.grid(row=i, column=0, padx=10, pady=5, sticky="w")
            self.menu_labels[item] = label
            quantity_entry = ttk.Entry(frame, width=5)
            quantity_entry.grid(row=i, column=1, padx=10, pady=5)
            self.menu_quantities[item] = quantity_entry
        self.currency_var = tk.StringVar()
        ttk.Label(frame, text="Currency:", font=("Arial", 12)).grid(row=len(self.menu_items) + 1, column=0, padx=10, pady=5)
        currency_dropdown = ttk.Combobox(frame, textvariable=self.currency_var, state="readonly", width=18, values=('USD', 'BDT'))
        currency_dropdown.grid(row=len(self.menu_items) + 1, column=1, padx=10, pady=5)
        currency_dropdown.current(0) 
        self.currency_var.trace('w', self.update_menu_prices)
        # Place Order button
        order_button = ttk.Button(frame, text="Place Order", command=self.place_order)
        order_button.grid(row=len(self.menu_items) + 2, columnspan=3, padx=10, pady=10)
        self.total_label = ttk.Label(frame, text="Total: $0.00", font=("Arial", 12, "bold"))
        self.total_label.grid(row=len(self.menu_items) + 2, column=2, padx=10, pady=5)
    def setup_background(self, root):
        bg_width, bg_height = 800, 600
        canvas = tk.Canvas(root, width=bg_width, height=bg_height)
        canvas.pack()
        try:
            original_image = tk.PhotoImage(file="background.png")
            # safe subsample: prevent division by zero
            sx = max(1, original_image.width() // bg_width)
            sy = max(1, original_image.height() // bg_height)
            background_image = original_image.subsample(sx, sy)
            canvas.create_image(0, 0, anchor=tk.NW, image=background_image)
            canvas.image = background_image
        except Exception:
            pass
    def update_menu_prices(self, *args):
        currency = self.currency_var.get()
        symbol = "৳" if currency == "BDT" else "$"
        rate = self.exchange_rate if currency == "BDT" else 1
        for item, label in self.menu_labels.items():
            price = self.menu_items[item] * rate
            label.config(text=f"{item} ({symbol}{price:.2f}):")
    def place_order(self):
        total_cost = 0.0
        order_summary = "Order Summary:\n"
        currency = self.currency_var.get()
        symbol = "৳" if currency == "BDT" else "$"
        rate = self.exchange_rate if currency == "BDT" else 1
        for item, entry in self.menu_quantities.items():
            raw = entry.get().strip()
            if raw == "":
                quantity = 0
            elif raw.isdigit():
                quantity = int(raw)
            else:
                messagebox.showerror("Invalid Input", f"Enter a valid non-negative integer quantity for '{item}'.")
                return
            if quantity > 0:
                price = self.menu_items[item] * rate
                cost = quantity * price
                total_cost += cost
                order_summary += f"{item}: {quantity} x {symbol}{price:.2f} = {symbol}{cost:.2f}\n"
        if total_cost > 0:
            order_summary += f"\nTotal Cost: {symbol}{total_cost:.2f}"
            messagebox.showinfo("Order Placed", order_summary)
            if currency == "BDT":
                self.total_label.config(text=f"Total: {symbol}{total_cost:.2f}")
            else:
                self.total_label.config(text=f"Total: {symbol}{total_cost:.2f}")
        else:
            messagebox.showerror("Error", "Please order at least one item.")
if __name__ == "__main__":
    root = tk.Tk()
    app = RestaurantOrderManagement(root)
    root.geometry("800x600")
    root.mainloop()