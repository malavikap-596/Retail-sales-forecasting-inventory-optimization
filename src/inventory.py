import numpy as np

def calculate_inventory(df, lead_time=7, service_level=1.65):
    """
    Calculate Safety Stock and Reorder Point
    """

    avg_demand = df['Weekly_Sales'].mean()
    std_dev = df['Weekly_Sales'].std()

    # Safety Stock formula
    safety_stock = service_level * std_dev * np.sqrt(lead_time)

    # Reorder Point
    reorder_point = (avg_demand * lead_time) + safety_stock

    return {
        "average_demand": avg_demand,
        "safety_stock": safety_stock,
        "reorder_point": reorder_point
    }