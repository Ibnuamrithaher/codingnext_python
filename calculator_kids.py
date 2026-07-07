import tkinter as tk
from tkinter import messagebox

# ==========================================
# DISCOUNT CALCULATOR FOR KIDS
# ==========================================

# Create the Main Application Window
window = tk.Tk()
window.title("Discount Calculator")
window.geometry("350x300")
# Create a Text (Label) and an Input Box for the Price
price_text = tk.Label(window, text="What is the Original Price?")
price_text.pack(pady=(20, 5))

price_box = tk.Entry(window, width=20)
price_box.pack(pady=(0, 10))

# Create a Text and an Input Box for the Discount
discount_text = tk.Label(window, text="What is the Discount (%)?")
discount_text.pack(pady=(5, 5))

discount_box = tk.Entry(window, width=20)
discount_box.pack(pady=(0, 15))

# Create a place to show the Final Answer
answer_text = tk.Label(window, text="Final Price: Rp 0")

# Create a Function (Machine) to Calculate the Discount
def calculate_discount():
    try:
        # Get the numbers typed in the boxes
        price_input = price_box.get()
        discount_input = discount_box.get()
        
        # Change the text into math numbers (decimals/floats)
        number_price = float(price_input)
        number_discount = float(discount_input)
        
        # Math Formula: Calculate the money saved
        money_saved = number_price * (number_discount / 100)
        
        # Final price is the original price minus the money saved
        final_price = number_price - money_saved
        
        # Show the answer on the screen
        answer_text.config(text=f"Final Price: Rp {final_price:.2f}")
        
    except ValueError:
        # If they type letters instead of numbers, show a warning!
        messagebox.showerror("Oops!", "Please type numbers only!")

# Create a Button to start Calculating
calculate_button = tk.Button(window, text="Calculate Now!", command=calculate_discount)
calculate_button.pack(pady=(5, 20))

# Put the answer text at the very bottom
answer_text.pack(pady=(10, 10))

# Turn on the application so it keeps running
window.mainloop()
