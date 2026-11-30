import pandas as pd
laptops = pd.DataFrame({
    "brand": ["Dell", "HP", "Lenovo", "Dell", "HP", "Lenovo", "Asus", "Asus"],
    "ram_gb": [8, 16, 8, 16, 8, 16, 16, 8],
    "price": [95, 140, 85, 150, 90, 135, 120, 80]
})
print("Shape:", laptops.shape)
filtered = laptops[
    (laptops["ram_gb"] >= 16) &
    (laptops["price"] < 140)
]
print("\nLaptops with at least 16 GB RAM and price below 140:")
print(filtered)
average_price = laptops.groupby("brand")["price"].mean()
average_price = average_price.sort_values(ascending=False)
print("\nAverage price by brand:")
print(average_price)
laptops["price_per_gb"] = (
    laptops["price"] / laptops["ram_gb"]
).round(1)
cheapest = laptops.sort_values(
    by="price_per_gb"
).head(2)
print("\nTwo cheapest laptops per GB:")
print(cheapest)
print("\nDell laptops:")
print(laptops[laptops["brand"] == "Dell"])