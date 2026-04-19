# ================================
# Retail Sales Forecasting Project
# Main Pipeline Script
# ================================

# Imports
import pandas as pd
import matplotlib.pyplot as plt

from src.utils import create_dirs, load_data, save_dataframe
from src.data_preprocessing import preprocess_data
from src.feature_engineering import create_features
from src.forecasting import simple_forecast, plot_forecast
from src.inventory import calculate_inventory


# ================================
# STEP 1: Setup directories
# ================================
create_dirs()


# ================================
# STEP 2: Load data
# ================================
print("Loading data...")
df = load_data("data/raw/walmart_sales.csv")


# ================================
# STEP 3: Data Preprocessing
# ================================
print("Preprocessing data...")
df = preprocess_data(df)


# ================================
# STEP 4: Feature Engineering
# ================================
print("Creating features...")
df = create_features(df)

# Save cleaned data
save_dataframe(df, "data/processed/cleaned_sales.csv")


# ================================
# STEP 5: EDA - Sales Trend Plot
# ================================
print("Generating EDA plots...")

plt.figure(figsize=(12, 6))
df.groupby('Date')['Weekly_Sales'].sum().plot()

plt.title("Sales Trend Over Time")
plt.xlabel("Date")
plt.ylabel("Sales")

# Save plot
plt.savefig("outputs/plots/sales_trend.png")
plt.close()


# ================================
# STEP 6: Forecasting (Simple Model)
# ================================
print("Running forecasting model...")

df = simple_forecast(df)

# Save forecast results
df[['Date', 'forecast']].to_csv("outputs/forecasts.csv", index=False)

# Plot forecast
plot_forecast(df)


# ================================
# STEP 7: Inventory Optimization
# ================================
print("Calculating inventory metrics...")

inventory = calculate_inventory(df)

print("\nInventory Insights:")
for key, value in inventory.items():
    print(f"{key}: {value}")


# Save inventory report
inv_df = pd.DataFrame([inventory])
inv_df.to_csv("outputs/inventory_report.csv", index=False)


# ================================
# DONE
# ================================
print("\n✅ Pipeline executed successfully!")
print("Check 'outputs/' folder for results.")