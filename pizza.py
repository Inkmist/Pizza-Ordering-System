import tkinter as tk
from tkinter import ttk, messagebox

#price list
pizza_prices = {
    "Pepperoni": 280,
    "Cheese": 200,
    "Mushroom": 300,
    
}
 
size_prices = {
    "Small": 0,
    "Medium": 50,
    "Large": 100
}
 
topping_prices = {
    "Extra Cheese": 30,   
    "Olive": 40,
    "Onions": 40
    
}


#main window
window = tk.Tk()
window.title("Pizza Ordering System")
window.geometry("850x800")
window.resizable(True, True)
window.configure(bg="black")

#"#2d2d2d"

#variable
pizza_var = tk.StringVar(value="Pepperoni")
size_var = tk.StringVar(value="Small")
quantity_var = tk.IntVar(value=1)
 
topping_vars = {
    topping: tk.BooleanVar(value=False)
    for topping in topping_prices
}

#title
title = tk.Label(
    window,
    text="PIZZA ORDERING SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#181717",
    fg="red"
)
title.pack(pady=20)

#container
main_frame = tk.Frame(
    window,
    bg= "#2d2d2d"
)
main_frame.pack(fill="both", expand=True, padx=18, pady=7)


#order frame
order_frame = tk.Frame(
    main_frame,
    bg="#2c2b2b",
    padx=18,
    pady=7
)
order_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))


#pizza drop down flavor/ display
#display
tk.Label(
    order_frame,                
    text ="Available Pizza Kinds:",
    font=("Arial", 12, "bold"),
    bg="orangered",
    fg="white"
).pack(anchor="w")


pizza_list = "\n".join(
    [f"• {pizza}: ₱{price}" for pizza, price in pizza_prices.items()]
)

tk.Label(
    order_frame,
    text=pizza_list,
    font=("Arial", 10),
    bg="#2d2d2d",
    fg="white",
    justify="left"
).pack(anchor="w", pady=(5, 10))



tk.Label(
    order_frame,
    text="Select Pizza Kind:",
    font=("Arial", 12, "bold"),
    bg="tomato",
    fg="white"
).pack(anchor="w")
 
pizza_dropdown = ttk.Combobox(
    order_frame,
    textvariable=pizza_var,
    values=list(pizza_prices.keys()),
    state="readonly",
    font=("Arial", 11)
)
pizza_dropdown.pack(fill="x", pady=8)


#pizza size
tk.Label(
    order_frame,
    text="Select Pizza Size:",
    font=("Arial", 12, "bold"),
    bg="tomato",
    fg="white"
).pack(anchor="w", pady=(12, 5))
 
for size, price in size_prices.items():
 
    tk.Radiobutton(
        order_frame,
        text=f"{size} (+₱{price})",
        variable=size_var,
        value=size,
        font=("Arial", 11),
        bg="#2c2b2b",
        fg="white",
        selectcolor="#444444",
        activebackground="#2d2d2d",
        activeforeground="white"
    ).pack(anchor="w")


#extra toppings
tk.Label(
    order_frame,
    text="Select Extra Toppings:",
    font=("Arial", 12, "bold"),
    bg="tomato",
    fg="white"
).pack(anchor="w", pady=(12, 5))
 
for topping, price in topping_prices.items():
 
    tk.Checkbutton(
        order_frame,
        text=f"{topping} (+₱{price})",
        variable=topping_vars[topping],
        font=("Arial", 11),
        bg="#2c2b2b",
        fg="white",
        selectcolor="#444444",
        activebackground="#2d2d2d",
        activeforeground="white"
    ).pack(anchor="w")    


#quantity
tk.Label(
    order_frame,
    text="Quantity:",
    font=("Arial", 12, "bold"),
    bg="tomato",
    fg="white"
).pack(anchor="w", pady=(12, 5))
 
quantity_spinbox = tk.Spinbox(
    order_frame,
    from_=1,
    to=50,
    textvariable=quantity_var,
    font=("Arial", 12),
    width=10
)
quantity_spinbox.pack(anchor="w")    


#function calculate total
def calculate_total():
 
    pizza = pizza_var.get()
    size = size_var.get()
    try:
        quantity = int(quantity_var.get())
        if quantity < 1 or quantity > 50:
            raise ValueError
        
    except (ValueError, tk.TclError):
 
        messagebox.showerror(
            "Invalid Quantity",
            "Please enter a quantity between 1 and 50."
        )    
        return


    confirm = messagebox.askyesno(
        "Confirm Order",
        "Are you sure you want to place this order?"
    )
 
    if not confirm:
        return
    pizza = pizza_var.get()
    size = size_var.get()
    pizza_price = pizza_prices[pizza]
    size_price = size_prices[size]


    selected_toppings = [
        topping
        for topping, variable in topping_vars.items()
        if variable.get()
    ]
 
    topping_price = sum(
        topping_prices[topping]
        for topping in selected_toppings
    )

    total_per_pizza = pizza_price + size_price + topping_price
    total = total_per_pizza * quantity


    receipt_text.delete("1.0", tk.END)
 
    receipt_text.insert(
        tk.END,
        "     ========== ORDER RECEIPT ==========\n\n"
    )
 
    receipt_text.insert(tk.END, f"      Pizza Kind: {pizza}\n")
    receipt_text.insert(tk.END, f"      Pizza Size: {size}\n")
    receipt_text.insert(tk.END, f"      Quantity: {quantity}\n")

    receipt_text.insert(
           tk.END,
           "     ____________________________________\n\n"
       )
    receipt_text.insert(tk.END, f"      Base Price: ₱{pizza_price}\n")
    receipt_text.insert(tk.END, f"      Size Price: + ₱{size_price}\n")
    receipt_text.insert(tk.END, f"      Topping Price: ₱{topping_price}\n")
    


    if selected_toppings:
        for topping in selected_toppings:
            receipt_text.insert(
                tk.END,
                f"       - {topping}: ₱{topping_prices[topping]}\n"
            )
    else:
        receipt_text.insert(tk.END, "      No extra toppings\n")


    receipt_text.insert(
               tk.END,
               "     ____________________________________\n\n"
           )
    receipt_text.insert(tk.END, f"      TOTAL AMOUNT: ₱{total:,.2f}\n")



#function reset order
def reset_order():
 
    pizza_var.set("Pepperoni")
    size_var.set("Small")
    quantity_var.set(1)
 
    for variable in topping_vars.values():
        variable.set(False)
 
    receipt_text.delete("1.0", tk.END)


#button
button_frame = tk.Frame(
    order_frame,
    bg="#2c2b2b",
)
button_frame.pack(pady=(40, 15), anchor="center")
 
calculate_button = tk.Button(
    button_frame,
    text="PLACE ORDER",
    font=("Arial", 11, "bold"),
    bg="orangered",
    fg="white",
    width=18,
    command=calculate_total
)
calculate_button.grid(row=0, column=0, padx=8)

 
reset_button = tk.Button(
    button_frame,
    text="RESET",
    font=("Arial", 11, "bold"),
    bg="#646464",
    fg="white",
    width=12,
    command=reset_order
)
reset_button.grid(row=0, column=1, padx=8)


#order summary
summary_frame = tk.Frame(
    main_frame,
    bg="#2d2d2d",
    padx=18,
    pady=7
)
summary_frame.pack(side="right", fill="both", expand=True, padx=(10, 0))

tk.Label(
    summary_frame,
    text="ORDER SUMMARY",
    font=("Arial", 14, "bold"),
    bg="orangered",
    fg="white"
).pack(pady=5)

receipt_text = tk.Text(
    summary_frame,
    height=25,
    width=40,
    font=("Consolas", 11),
    bg="#363636",
    fg="white",
    insertbackground="white"
)
receipt_text.pack(fill="both", expand=True, pady=10)


#run
window.mainloop()

