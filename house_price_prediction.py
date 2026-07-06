# Import libraries
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# Create sample dataset
data = {
    "Area": [1000,1200,1500,1800,2000,2200,2500,2700,3000,3500],
    "Bedrooms": [2,2,3,3,4,4,4,5,5,5],
    "Bathrooms": [1,2,2,2,3,3,3,4,4,4],
    "Price": [3000000,3500000,4500000,5000000,6000000,
              6500000,7500000,8000000,9000000,10000000]
}

df = pd.DataFrame(data)

# Features and target
X = df[["Area","Bedrooms","Bathrooms"]]
y = df["Price"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Error
mae = mean_absolute_error(y_test, predictions)

print("Mean Absolute Error:", mae)

# Predict a new house
sample = pd.DataFrame({
    "Area": [2400],
    "Bedrooms": [4],
    "Bathrooms": [3]
})

predicted_price = model.predict(sample)

print("Predicted House Price: ₹", round(predicted_price[0]))

# Graph
plt.scatter(y_test, predictions)
plt.xlabel("Actual Price")
plt.ylabel("Predicted Price")
plt.title("House Price Prediction")
plt.show()