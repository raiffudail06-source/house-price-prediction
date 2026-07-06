import pandas as pd

data = {
    "Area": [1000,1200,1500,1800,2000,2200,2500,2700,3000,3500],
    "Bedrooms": [2,2,3,3,4,4,4,5,5,5],
    "Bathrooms": [1,2,2,2,3,3,3,4,4,4],
    "Price": [3000000,3500000,4500000,5000000,6000000,
              6500000,7500000,8000000,9000000,10000000]
}

df = pd.DataFrame(data)

df.to_csv("dataset/house_prices.csv", index=False)

print("Dataset created successfully!")