"""
Data Generator for Fuel Station Sales
Generates realistic hourly fuel sales data for analysis
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_fuel_sales_data(days=30, seed=42):
    """
    Generate realistic fuel sales data
    
    Parameters:
    - days: Number of days to generate data for (default: 30)
    - seed: Random seed for reproducibility (default: 42)
    """
    np.random.seed(seed)
    
    # Start date
    start_date = datetime.now() - timedelta(days=days)
    
    # Generate hourly timestamps
    timestamps = []
    for day in range(days):
        for hour in range(24):
            timestamp = start_date + timedelta(days=day, hours=hour)
            timestamps.append(timestamp)
    
    # Create DataFrame
    df = pd.DataFrame({'timestamp': timestamps})
    df['hour'] = df['timestamp'].dt.hour
    df['day_of_week'] = df['timestamp'].dt.dayofweek
    
    # Define base demand patterns (higher during rush hours)
    base_demand = {
        0: 30, 1: 20, 2: 15, 3: 15, 4: 25, 5: 80,   # Late night to early morning
        6: 150, 7: 200, 8: 180, 9: 120, 10: 100, 11: 110,  # Morning rush
        12: 130, 13: 140, 14: 120, 15: 130, 16: 170, 17: 220,  # Afternoon to evening rush
        18: 190, 19: 150, 20: 120, 21: 90, 22: 70, 23: 45  # Evening to night
    }
    
    # Apply base demand
    df['base_liters'] = df['hour'].map(base_demand)
    
    # Add weekend adjustments (slightly different patterns)
    weekend_multiplier = np.where(df['day_of_week'] >= 5, 1.15, 1.0)
    
    # Add random variation
    random_variation = np.random.normal(1.0, 0.15, len(df))
    random_variation = np.clip(random_variation, 0.7, 1.4)  # Limit extreme values
    
    # Calculate final liters sold
    df['liters_sold'] = df['base_liters'] * weekend_multiplier * random_variation
    df['liters_sold'] = df['liters_sold'].round(2)
    
    # Calculate transactions (average 35 liters per transaction)
    avg_liters_per_transaction = 35
    df['transactions'] = (df['liters_sold'] / avg_liters_per_transaction).round(0).astype(int)
    df['transactions'] = df['transactions'].clip(lower=1)  # At least 1 transaction
    
    # Calculate revenue (assuming average price of $1.45 per liter)
    price_per_liter = 1.45
    df['revenue'] = (df['liters_sold'] * price_per_liter).round(2)
    
    # Select final columns
    final_df = df[['timestamp', 'liters_sold', 'transactions', 'revenue']]
    
    return final_df

def save_data(df, filename='fuel_sales_data.csv'):
    """Save generated data to CSV file"""
    df.to_csv(filename, index=False)
    print(f"Data saved to {filename}")
    print(f"Total records: {len(df)}")
    print(f"Date range: {df['timestamp'].min()} to {df['timestamp'].max()}")
    print(f"\nSample data:")
    print(df.head(10))

def main():
    """Main execution function"""
    print("="*60)
    print("FUEL SALES DATA GENERATOR")
    print("="*60)
    
    # Generate data for 30 days
    print("\nGenerating 30 days of hourly fuel sales data...")
    df = generate_fuel_sales_data(days=30, seed=42)
    
    # Save to CSV
    print("\nSaving data to CSV file...")
    save_data(df, 'fuel_sales_data.csv')
    
    # Display summary statistics
    print("\n" + "="*60)
    print("DATA SUMMARY")
    print("="*60)
    print(f"\nTotal Liters Sold: {df['liters_sold'].sum():,.2f}")
    print(f"Total Revenue: ${df['revenue'].sum():,.2f}")
    print(f"Total Transactions: {df['transactions'].sum():,}")
    print(f"Average Liters per Hour: {df['liters_sold'].mean():.2f}")
    print(f"Average Revenue per Hour: ${df['revenue'].mean():.2f}")
    
    print("\n" + "="*60)
    print("DATA GENERATION COMPLETE!")
    print("="*60)
    print("\nYou can now run 'python fuel_sales_analysis.py' to analyze the data.")

if __name__ == "__main__":
    main()
