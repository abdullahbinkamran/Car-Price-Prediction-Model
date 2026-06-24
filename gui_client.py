import tkinter as tk
from tkinter import ttk, messagebox
import requests

BASE_URL = "http://127.0.0.1:5000"

class CarPriceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Car Price Prediction System")
        self.root.geometry("500x650")
        self.root.configure(bg="#f4f6f9")
        
        # Apply modern styling
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.setup_styles()
        
        # App Header
        header_frame = tk.Frame(root, bg="#2c3e50", height=80)
        header_frame.pack(fill="x", side="top")
        header_label = tk.Label(header_frame, text="🚗 Car Price Predictor", font=("Helvetica", 18, "bold"), fg="white", bg="#2c3e50")
        header_label.pack(pady=20)
        
        # Main Form Container
        self.main_frame = tk.Frame(root, bg="#f4f6f9", padx=30, pady=20)
        self.main_frame.pack(fill="both", expand=True)
        
        # Initialize Variables
        self.manufacturer_var = tk.StringVar()
        self.transmission_var = tk.StringVar(value="Automatic")
        
        # Build UI Elements
        self.create_widgets()
        
        # Safe Initialization: Let window render completely before hitting the API
        self.root.after(100, self.load_manufacturers)

    def setup_styles(self):
        self.style.configure("TLabel", font=("Helvetica", 11), background="#f4f6f9", foreground="#333333")
        self.style.configure("TButton", font=("Helvetica", 11, "bold"), background="#2980b9", foreground="white", padding=8)
        self.style.map("TButton", background=[("active", "#3498db")])
        self.style.configure("TCombobox", font=("Helvetica", 11), padding=5)
        self.style.configure("TRadiobutton", font=("Helvetica", 11), background="#f4f6f9")

    def create_widgets(self):
        # Manufacturer
        ttk.Label(self.main_frame, text="Select Manufacturer:").pack(anchor="w", pady=(10, 2))
        self.manufacturer_combo = ttk.Combobox(self.main_frame, textvariable=self.manufacturer_var, state="readonly")
        self.manufacturer_combo.pack(fill="x", pady=5)
        
        # Model Year
        ttk.Label(self.main_frame, text="Model Year (e.g., 2022):").pack(anchor="w", pady=(10, 2))
        self.year_entry = ttk.Entry(self.main_frame, font=("Helvetica", 11))
        self.year_entry.pack(fill="x", pady=5)
        
        # Engine CC
        ttk.Label(self.main_frame, text="Engine Displacement (CC):").pack(anchor="w", pady=(10, 2))
        self.engine_entry = ttk.Entry(self.main_frame, font=("Helvetica", 11))
        self.engine_entry.pack(fill="x", pady=5)
        
        # Mileage
        ttk.Label(self.main_frame, text="Mileage driven (KM):").pack(anchor="w", pady=(10, 2))
        self.mileage_entry = ttk.Entry(self.main_frame, font=("Helvetica", 11))
        self.mileage_entry.pack(fill="x", pady=5)
        
        # Transmission
        ttk.Label(self.main_frame, text="Transmission:").pack(anchor="w", pady=(10, 2))
        trans_frame = tk.Frame(self.main_frame, bg="#f4f6f9")
        trans_frame.pack(fill="x", pady=5)
        ttk.Radiobutton(trans_frame, text="Automatic", variable=self.transmission_var, value="Automatic").pack(side="left", padx=(0, 20))
        ttk.Radiobutton(trans_frame, text="Manual", variable=self.transmission_var, value="Manual").pack(side="left")
        
        # Predict Button
        predict_btn = ttk.Button(self.main_frame, text="Predict Valuation", command=self.send_prediction)
        predict_btn.pack(fill="x", pady=25)
        
        # Divider Line
        ttk.Separator(self.main_frame, orient="horizontal").pack(fill="x", pady=10)
        
        # Result Display Box
        self.result_card = tk.Frame(self.main_frame, bg="#e8f4f8", bd=1, relief="groove", padx=15, pady=15)
        self.result_card.pack(fill="x", pady=10)
        
        self.result_label = tk.Label(self.result_card, text="Enter details and click Predict", font=("Helvetica", 12, "italic"), bg="#e8f4f8", fg="#555555")
        self.result_label.pack()

    def load_manufacturers(self):
        try:
            # Added absolute safety timeout
            resp = requests.get(f"{BASE_URL}/manufacturers", timeout=5)
            if resp.status_code == 200:
                names = resp.json().get("manufacturers", [])
                self.manufacturer_combo['values'] = names
                if names:
                    self.manufacturer_combo.current(0)
            else:
                messagebox.showerror("Server Error", f"Failed to retrieve data. Status code: {resp.status_code}")
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
            messagebox.showerror("Connection Error", "Could not connect to Flask API backend.\nMake sure your 'app.py' server script is running first!")

    def send_prediction(self):
        # Form Validation
        if not self.manufacturer_var.get() or not self.year_entry.get() or not self.engine_entry.get() or not self.mileage_entry.get():
            messagebox.showwarning("Incomplete Fields", "Please populate all input fields before running prediction.")
            return
            
        try:
            body = {
                "manufacturer" : self.manufacturer_var.get(),
                "modelDate"    : int(self.year_entry.get()),
                "Engine_CC"    : float(self.engine_entry.get()),
                "Mileage_KM"   : float(self.mileage_entry.get()),
                "Transmission" : self.transmission_var.get()
            }
            
            # Added absolute safety timeout
            resp = requests.post(f"{BASE_URL}/predict", json=body, timeout=5)
            if resp.status_code == 200:
                result = resp.json()
                price = result['predicted_price']
                self.result_label.config(
                    text=f"Estimated Price:\n{price}", 
                    font=("Helvetica", 16, "bold"), 
                    fg="#2e7d32"
                )
            else:
                messagebox.showerror("Prediction Error", f"API responded with code: {resp.status_code}")
                
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid numeric digits for Year, Engine size, and Mileage.")
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
            messagebox.showerror("Connection Error", "API went offline or is unreachable at the moment.")

if __name__ == "__main__":
    root = tk.Tk()
    app = CarPriceApp(root)
    root.mainloop()