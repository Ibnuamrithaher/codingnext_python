import tkinter as tk
from tkinter import messagebox

class DiscountCalculatorTk(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Discount Calculator")
        self.geometry("350x300")
        self.resizable(False, False)

        # Original Price Label & Entry
        self.price_label = tk.Label(self, text="Original Price:")
        self.price_label.pack(pady=(20, 5))
        
        self.price_entry = tk.Entry(self, width=25)
        self.price_entry.pack(pady=(0, 10))

        # Discount Label & Entry
        self.discount_label = tk.Label(self, text="Discount (%):")
        self.discount_label.pack(pady=(5, 5))
        
        self.discount_entry = tk.Entry(self, width=25)
        self.discount_entry.pack(pady=(0, 15))

        # Calculate Button
        self.calc_button = tk.Button(self, text="Calculate", command=self.calculate)
        self.calc_button.pack(pady=(5, 20))

        # Final Price Label
        self.result_label = tk.Label(self, text="Final Price: Rp. 0.00")
        self.result_label.pack(pady=(10, 10))

    def calculate(self):
        try:
            price_text = self.price_entry.get().strip()
            discount_text = self.discount_entry.get().strip()
            
            if not price_text or not discount_text:
                self.result_label.config(text="Mohon isi kedua kotak tersebut!")
                return
                
            price = float(price_text)
            discount = float(discount_text)
            
            # Menghitung diskon
            discount_amount = price * (discount / 100)
            final_price = price - discount_amount
            
            # Format 2 desimal seperti di gambar
            self.result_label.config(text=f"Final Price: Rp. {final_price:.2f}")
        except ValueError:
            messagebox.showerror("Input Error", "Input harus berupa angka!")

if __name__ == "__main__":
    app = DiscountCalculatorTk()
    app.mainloop()
