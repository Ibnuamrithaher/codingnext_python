import customtkinter as ctk

class DiscountCalculator(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Discount Calculator")
        self.geometry("400x450")
        self.resizable(False, False)
        
        # Set theme
        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("blue")

        # Title Label
        self.title_label = ctk.CTkLabel(self, text="Discount Calculator", font=ctk.CTkFont(size=24, weight="bold"))
        self.title_label.pack(pady=(30, 20))

        # Price Input
        self.price_label = ctk.CTkLabel(self, text="Original Price:", font=ctk.CTkFont(size=14))
        self.price_label.pack(anchor="w", padx=40)
        
        self.price_entry = ctk.CTkEntry(self, placeholder_text="Misal: 1000", width=320, height=40)
        self.price_entry.pack(pady=(5, 20))

        # Discount Input
        self.discount_label = ctk.CTkLabel(self, text="Discount (%):", font=ctk.CTkFont(size=14))
        self.discount_label.pack(anchor="w", padx=40)
        
        self.discount_entry = ctk.CTkEntry(self, placeholder_text="Misal: 20", width=320, height=40)
        self.discount_entry.pack(pady=(5, 20))

        # Calculate Button
        self.calc_button = ctk.CTkButton(self, text="Calculate", command=self.calculate, width=320, height=45, font=ctk.CTkFont(size=15, weight="bold"))
        self.calc_button.pack(pady=(10, 20))

        # Result Display
        self.result_label = ctk.CTkLabel(self, text="Final Price: 0", font=ctk.CTkFont(size=20, weight="bold"), text_color="#2FA572")
        self.result_label.pack(pady=10)

    def calculate(self):
        try:
            price_text = self.price_entry.get().strip()
            discount_text = self.discount_entry.get().strip()
            
            if not price_text or not discount_text:
                self.result_label.configure(text="Masukkan angka valid!", text_color="#E74C3C")
                return
                
            price = float(price_text)
            discount = float(discount_text)
            
            # Assuming discount is percentage based on user prompt usually means 20%
            discount_amount = price * (discount / 100)
            final_price = price - discount_amount
            
            # Formatting to remove trailing zeros if it's an integer
            if final_price.is_integer():
                formatted_price = f"{int(final_price):,}"
            else:
                formatted_price = f"{final_price:,.2f}"
                
            self.result_label.configure(text=f"Final Price: {formatted_price}", text_color="#2FA572")
        except ValueError:
            self.result_label.configure(text="Input harus berupa angka!", text_color="#E74C3C")

if __name__ == "__main__":
    app = DiscountCalculator()
    app.mainloop()
