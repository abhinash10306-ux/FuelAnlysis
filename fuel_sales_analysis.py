"""
Fuel Station Sales Analysis
Analyzes hourly fuel sales data to identify peak demand hours
Features: Data analysis, visualization, and descriptive statistics
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime

def load_data(filename):
    """Load fuel sales data from CSV file"""
    try:
        df = pd.read_csv(filename)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        return df
    except FileNotFoundError:
        print(f"Error: {filename} not found. Please run generate_data.py first.")
        return None

def analyze_hourly_sales(df):
    """Analyze sales by hour of day"""
    # Extract hour from timestamp
    df['hour'] = df['timestamp'].dt.hour
    
    # Group by hour and calculate total sales
    hourly_sales = df.groupby('hour').agg({
        'liters_sold': 'sum',
        'revenue': 'sum',
        'transactions': 'sum'
    }).reset_index()
    
    return hourly_sales

def find_peak_hours(hourly_sales, top_n=5):
    """Identify peak demand hours based on fuel sales"""
    peak_hours = hourly_sales.nlargest(top_n, 'liters_sold')[['hour', 'liters_sold']]
    return peak_hours

def calculate_descriptive_stats(df, hourly_sales):
    """Calculate comprehensive descriptive statistics"""
    print("\n" + "="*60)
    print("DESCRIPTIVE STATISTICS - OVERALL DATA")
    print("="*60)
    
    # Overall statistics
    print(f"\nTotal Records: {len(df)}")
    print(f"Date Range: {df['timestamp'].min()} to {df['timestamp'].max()}")
    
    print("\n--- Liters Sold Statistics ---")
    print(df['liters_sold'].describe())
    
    print("\n--- Revenue Statistics ---")
    print(df['revenue'].describe())
    
    print("\n--- Transactions Statistics ---")
    print(df['transactions'].describe())
    
    print("\n" + "="*60)
    print("HOURLY ANALYSIS")
    print("="*60)
    
    # Hourly statistics
    print("\n--- Average Liters Sold Per Hour ---")
    print(hourly_sales[['hour', 'liters_sold']].to_string(index=False))
    
    print("\n--- Average Revenue Per Hour ---")
    print(hourly_sales[['hour', 'revenue']].to_string(index=False))

def create_visualizations(hourly_sales, peak_hours):
    """Create enhanced visualizations for fuel sales analysis"""
    # Set modern style
    plt.style.use('seaborn-v0_8-darkgrid')
    
    fig, axes = plt.subplots(2, 2, figsize=(18, 12))
    fig.patch.set_facecolor('#f8f9fa')
    fig.suptitle('🔥 Fuel Station Sales Analysis Dashboard', 
                 fontsize=20, fontweight='bold', color='#1a1a1a', y=0.995)
    
    # Color palette
    colors = {
        'primary': '#FF6B6B',
        'secondary': '#4ECDC4',
        'accent': '#FFE66D',
        'dark': '#2C3E50',
        'success': '#51CF66'
    }
    
    # Plot 1: Hourly Liters Sold with Area Fill
    axes[0, 0].fill_between(hourly_sales['hour'], hourly_sales['liters_sold'], 
                             alpha=0.3, color=colors['primary'])
    axes[0, 0].plot(hourly_sales['hour'], hourly_sales['liters_sold'], 
                     marker='o', linewidth=3, markersize=8, color=colors['primary'],
                     markeredgecolor='white', markeredgewidth=2, label='Sales Volume')
    
    # Highlight peak hours
    peak_hour_list = peak_hours['hour'].tolist()
    peak_values = hourly_sales[hourly_sales['hour'].isin(peak_hour_list)]
    axes[0, 0].scatter(peak_values['hour'], peak_values['liters_sold'], 
                       color=colors['accent'], s=200, zorder=5, 
                       label='Peak Hours', edgecolors=colors['dark'], linewidths=2)
    
    axes[0, 0].set_xlabel('Hour of Day', fontsize=13, fontweight='bold', color=colors['dark'])
    axes[0, 0].set_ylabel('Total Liters Sold', fontsize=13, fontweight='bold', color=colors['dark'])
    axes[0, 0].set_title('📊 Hourly Fuel Sales (Liters)', fontsize=14, fontweight='bold', 
                         color=colors['dark'], pad=15)
    axes[0, 0].grid(True, alpha=0.3, linestyle='--', linewidth=1)
    axes[0, 0].set_xticks(range(0, 24, 2))
    axes[0, 0].set_facecolor('#ffffff')
    axes[0, 0].legend(loc='upper left', framealpha=0.9, fontsize=10)
    
    # Add max/min annotations
    max_idx = hourly_sales['liters_sold'].idxmax()
    max_hour = hourly_sales.loc[max_idx, 'hour']
    max_value = hourly_sales.loc[max_idx, 'liters_sold']
    axes[0, 0].annotate(f'Max: {max_value:.0f}L', 
                        xy=(max_hour, max_value), 
                        xytext=(max_hour+2, max_value+500),
                        arrowprops=dict(arrowstyle='->', color=colors['dark'], lw=2),
                        fontsize=10, fontweight='bold', color=colors['dark'],
                        bbox=dict(boxstyle='round,pad=0.5', facecolor=colors['accent'], alpha=0.7))
    
    # Plot 2: Hourly Revenue with Gradient Effect
    revenue_gradient = axes[0, 1].fill_between(hourly_sales['hour'], 
                                                 hourly_sales['revenue'], 
                                                 alpha=0.4, color=colors['secondary'])
    axes[0, 1].plot(hourly_sales['hour'], hourly_sales['revenue'], 
                     marker='D', linewidth=3, markersize=7, color=colors['secondary'],
                     markeredgecolor='white', markeredgewidth=2, label='Revenue')
    
    axes[0, 1].set_xlabel('Hour of Day', fontsize=13, fontweight='bold', color=colors['dark'])
    axes[0, 1].set_ylabel('Total Revenue ($)', fontsize=13, fontweight='bold', color=colors['dark'])
    axes[0, 1].set_title('💰 Hourly Revenue Analysis', fontsize=14, fontweight='bold', 
                         color=colors['dark'], pad=15)
    axes[0, 1].grid(True, alpha=0.3, linestyle='--', linewidth=1)
    axes[0, 1].set_xticks(range(0, 24, 2))
    axes[0, 1].set_facecolor('#ffffff')
    axes[0, 1].legend(loc='upper left', framealpha=0.9, fontsize=10)
    
    # Format y-axis as currency
    axes[0, 1].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.1f}K'))
    
    # Plot 3: Hourly Transactions with Bar Chart
    bars = axes[1, 0].bar(hourly_sales['hour'], hourly_sales['transactions'], 
                          color=colors['success'], alpha=0.7, edgecolor=colors['dark'], 
                          linewidth=1.5, width=0.8)
    
    # Color peak hours differently
    for i, (hour, trans) in enumerate(zip(hourly_sales['hour'], hourly_sales['transactions'])):
        if hour in peak_hour_list:
            bars[i].set_color(colors['accent'])
            bars[i].set_alpha(0.9)
    
    axes[1, 0].set_xlabel('Hour of Day', fontsize=13, fontweight='bold', color=colors['dark'])
    axes[1, 0].set_ylabel('Total Transactions', fontsize=13, fontweight='bold', color=colors['dark'])
    axes[1, 0].set_title('🛒 Hourly Transaction Count', fontsize=14, fontweight='bold', 
                         color=colors['dark'], pad=15)
    axes[1, 0].grid(True, alpha=0.3, axis='y', linestyle='--', linewidth=1)
    axes[1, 0].set_xticks(range(0, 24, 2))
    axes[1, 0].set_facecolor('#ffffff')
    
    # Plot 4: Peak Hours Horizontal Bar Chart
    peak_sorted = peak_hours.sort_values('liters_sold', ascending=True)
    colors_gradient = plt.cm.RdYlGn_r(np.linspace(0.3, 0.8, len(peak_sorted)))
    
    bars_peak = axes[1, 1].barh(range(len(peak_sorted)), peak_sorted['liters_sold'], 
                                 color=colors_gradient, edgecolor=colors['dark'], 
                                 linewidth=2, height=0.6)
    
    # Add value labels on bars
    for i, (idx, row) in enumerate(peak_sorted.iterrows()):
        axes[1, 1].text(row['liters_sold'] + 100, i, f"{row['liters_sold']:.0f}L", 
                        va='center', fontweight='bold', fontsize=11, color=colors['dark'])
    
    # Format y-axis with time labels
    time_labels = [f"{int(h)}:00" for h in peak_sorted['hour']]
    axes[1, 1].set_yticks(range(len(peak_sorted)))
    axes[1, 1].set_yticklabels(time_labels, fontsize=11, fontweight='bold')
    axes[1, 1].set_xlabel('Liters Sold', fontsize=13, fontweight='bold', color=colors['dark'])
    axes[1, 1].set_title('⭐ Top 5 Peak Demand Hours', fontsize=14, fontweight='bold', 
                         color=colors['dark'], pad=15)
    axes[1, 1].grid(True, alpha=0.3, axis='x', linestyle='--', linewidth=1)
    axes[1, 1].set_facecolor('#ffffff')
    
    # Add ranking numbers
    for i in range(len(peak_sorted)):
        axes[1, 1].text(-200, i, f'#{len(peak_sorted)-i}', 
                        va='center', ha='right', fontweight='bold', 
                        fontsize=12, color='white',
                        bbox=dict(boxstyle='circle', facecolor=colors['primary'], alpha=0.8))
    
    plt.tight_layout()
    plt.savefig('fuel_sales_analysis.png', dpi=300, bbox_inches='tight', facecolor='#f8f9fa')
    print("\n✅ Visualization saved as 'fuel_sales_analysis.png'")
    plt.show()

def generate_peak_hours_report(peak_hours, hourly_sales):
    """Generate detailed report of peak demand hours"""
    print("\n" + "="*60)
    print("PEAK DEMAND HOURS REPORT")
    print("="*60)
    
    for idx, row in peak_hours.iterrows():
        hour = int(row['hour'])
        liters = row['liters_sold']
        
        # Get additional details for this hour
        hour_data = hourly_sales[hourly_sales['hour'] == hour].iloc[0]
        revenue = hour_data['revenue']
        transactions = hour_data['transactions']
        
        # Format hour display (e.g., 8 -> 8:00 AM)
        time_str = f"{hour % 12 if hour % 12 != 0 else 12}:00 {'AM' if hour < 12 else 'PM'}"
        
        print(f"\nHour: {time_str} ({hour}:00)")
        print(f"  - Liters Sold: {liters:,.2f}")
        print(f"  - Revenue: ${revenue:,.2f}")
        print(f"  - Transactions: {int(transactions)}")
        print(f"  - Avg Liters per Transaction: {liters/transactions:.2f}")

def main():
    """Main execution function"""
    print("="*60)
    print("FUEL STATION SALES ANALYSIS")
    print("="*60)
    
    # Load data
    print("\nLoading data...")
    df = load_data('fuel_sales_data.csv')
    
    if df is None:
        return
    
    print(f"Successfully loaded {len(df)} records")
    
    # Analyze hourly sales
    print("\nAnalyzing hourly sales patterns...")
    hourly_sales = analyze_hourly_sales(df)
    
    # Find peak hours
    print("\nIdentifying peak demand hours...")
    peak_hours = find_peak_hours(hourly_sales, top_n=5)
    
    # Generate reports
    generate_peak_hours_report(peak_hours, hourly_sales)
    
    # Calculate descriptive statistics
    calculate_descriptive_stats(df, hourly_sales)
    
    # Create visualizations
    print("\n" + "="*60)
    print("GENERATING VISUALIZATIONS")
    print("="*60)
    create_visualizations(hourly_sales, peak_hours)
    
    print("\n" + "="*60)
    print("ANALYSIS COMPLETE!")
    print("="*60)

if __name__ == "__main__":
    main()
