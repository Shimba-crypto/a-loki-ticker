import tkinter as tk
import requests

class PriceTicker:
    def __init__(self, root):
        self.root = root
        self.root.title("Loki Ticker")
        self.root.geometry("250x150")
        self.root.configure(bg="#1e1e2e")
        self.root.attributes("-topmost", True) # Always on top

        self.label = tk.Label(root, text="Loading...", font=("Arial", 14, "bold"), bg="#1e1e2e", fg="#a6e3a1")
        self.label.pack(expand=True)

        self.update_price()

    def update_price(self):
        try:
            # Fetching Bitcoin price from CoinGecko
            url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"
            data = requests.get(url).json()
            btc = data['bitcoin']['usd']
            eth = data['ethereum']['usd']
            
            self.label.config(text=f"BTC: ${btc:,}\nETH: ${eth:,}")
        except:
            self.label.config(text="Connection Error")
        
        # Refresh every 30 seconds
        self.root.after(30000, self.update_price)

if __name__ == "__main__":
    root = tk.Tk()
    app = PriceTicker(root)
    root.mainloop()