import tkinter as tk
from tkinter import messagebox

products = {
    'Laptop': {'price': 50000, 'stock': 10},
    'Mouse': {'price': 500, 'stock': 50}
}

cart = {}

def add_to_cart():
    product = product_var.get()
    try:
        qty = int(quantity_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Enter a valid quantity")
        return

    if qty <= 0:
        messagebox.showerror("Error", "Quantity must be positive")
        return
    if qty > products[product]['stock']:
        messagebox.showerror("Error", "Not enough stock")
        return

    cart[product] = cart.get(product, 0) + qty
    update_cart_display()

def update_cart_display():
    cart_text.delete('1.0', tk.END)
    if not cart:
        cart_text.insert(tk.END, "Cart is empty.")
        subtotal_var.set("₹0")
        discount_var.set("₹0")
        tax_var.set("₹0")
        total_var.set("₹0")
        return
    subtotal = 0
    for item, qty in cart.items():
        price = products[item]['price']
        amount = price * qty
        subtotal += amount
        cart_text.insert(tk.END, f"{item} × {qty} = ₹{amount}\n")

    discount = 0.1 * subtotal if subtotal > 50000 else 0
    taxed_amount = subtotal - discount
    tax = taxed_amount * 0.05
    total = taxed_amount + tax

    subtotal_var.set(f"₹{subtotal}")
    discount_var.set(f"₹{round(discount,2)}")
    tax_var.set(f"₹{round(tax,2)}")
    total_var.set(f"₹{round(total,2)}")

def remove_item():
    product = product_var.get()
    if product in cart:
        del cart[product]
        update_cart_display()
    else:
        messagebox.showinfo("Info", f"{product} is not in the cart.")

def reset_cart():
    cart.clear()
    update_cart_display()

root = tk.Tk()
root.geometry('600x500')
root.title("Shopping Cart Simulator")

product_var = tk.StringVar(value='Laptop')

tk.Label(root, text="Select Product:").grid(row=0, column=0, padx=5, pady=5)
product_menu = tk.OptionMenu(root, product_var, *products.keys())
product_menu.grid(row=0, column=1, padx=5, pady=5)

tk.Label(root, text="Quantity:").grid(row=1, column=0, padx=5, pady=5)
quantity_entry = tk.Entry(root)
quantity_entry.grid(row=1, column=1, padx=5, pady=5)
quantity_entry.insert(0, "1")

tk.Button(root, text="Add to Cart", command=add_to_cart).grid(row=2, column=0, columnspan=2, pady=10)
tk.Button(root, text="Remove Item", command=remove_item).grid(row=3, column=0, columnspan=2, pady=5)
tk.Button(root, text="Reset Cart", command=reset_cart).grid(row=4, column=0, columnspan=2, pady=5)

tk.Label(root, text="Cart:").grid(row=5, column=0, padx=5, pady=5)
cart_text = tk.Text(root, width=30, height=10)
cart_text.grid(row=5, column=1, padx=5, pady=5)

subtotal_var = tk.StringVar(value="₹0")
discount_var = tk.StringVar(value="₹0")
tax_var = tk.StringVar(value="₹0")
total_var = tk.StringVar(value="₹0")

tk.Label(root, text="Subtotal:").grid(row=6, column=0, padx=5, pady=2, sticky='e')
tk.Label(root, textvariable=subtotal_var).grid(row=6, column=1, sticky='w')
tk.Label(root, text="Discount:").grid(row=7, column=0, padx=5, pady=2, sticky='e')
tk.Label(root, textvariable=discount_var).grid(row=7, column=1, sticky='w')
tk.Label(root, text="Tax:").grid(row=8, column=0, padx=5, pady=2, sticky='e')
tk.Label(root, textvariable=tax_var).grid(row=8, column=1, sticky='w')
tk.Label(root, text="Total:").grid(row=9, column=0, padx=5, pady=2, sticky='e')
tk.Label(root, textvariable=total_var).grid(row=9, column=1, sticky='w')

root.mainloop()