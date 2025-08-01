import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
from config.settings import GOLD_DAILY_SUMMARY_PATH, GOLD_CUSTOMER_SPENDING_PATH

# Set style for better looking charts
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")


def read_gold_data():
    """Read data from Gold layer"""
    daily_summary_file = os.path.join(GOLD_DAILY_SUMMARY_PATH, 'daily_summary.parquet')
    customer_patterns_file = os.path.join(GOLD_CUSTOMER_SPENDING_PATH, 'customer_spending_patterns.parquet')
    type_analysis_file = os.path.join(GOLD_DAILY_SUMMARY_PATH, 'transaction_type_analysis.parquet')
    segment_analysis_file = os.path.join(GOLD_CUSTOMER_SPENDING_PATH, 'customer_segment_analysis.parquet')
    
    data = {}
    
    if os.path.exists(daily_summary_file):
        data['daily_summary'] = pd.read_parquet(daily_summary_file)
        print(f"Read daily summary: {len(data['daily_summary'])} records")
    
    if os.path.exists(customer_patterns_file):
        data['customer_patterns'] = pd.read_parquet(customer_patterns_file)
        print(f"Read customer patterns: {len(data['customer_patterns'])} records")
    
    if os.path.exists(type_analysis_file):
        data['type_analysis'] = pd.read_parquet(type_analysis_file)
        print(f"Read transaction type analysis: {len(data['type_analysis'])} records")
    
    if os.path.exists(segment_analysis_file):
        data['segment_analysis'] = pd.read_parquet(segment_analysis_file)
        print(f"Read segment analysis: {len(data['segment_analysis'])} records")
    
    return data


def create_daily_transaction_chart(df):
    """Create daily transaction volume chart"""
    plt.figure(figsize=(12, 6))
    
    # Convert TransactionDate to datetime for proper plotting
    df['TransactionDate'] = pd.to_datetime(df['TransactionDate'])
    
    plt.plot(df['TransactionDate'], df['TransactionCount'], marker='o', linewidth=2, markersize=8)
    plt.title('Daily Transaction Volume', fontsize=16, fontweight='bold')
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Number of Transactions', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Save chart
    output_path = os.path.join('reports', 'visualizations', 'daily_transactions.png')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved daily transaction chart to {output_path}")


def create_transaction_type_chart(df):
    """Create transaction type distribution chart"""
    plt.figure(figsize=(10, 6))
    
    # Create pie chart
    plt.pie(df['TransactionCount'], labels=df['TransactionType'], autopct='%1.1f%%', 
            startangle=90, explode=[0.05] * len(df))
    plt.title('Transaction Type Distribution', fontsize=16, fontweight='bold')
    plt.axis('equal')
    
    # Save chart
    output_path = os.path.join('reports', 'visualizations', 'transaction_types.png')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved transaction type chart to {output_path}")


def create_customer_segment_chart(df):
    """Create customer segment analysis chart"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # Chart 1: Total Amount by Segment
    bars1 = ax1.bar(df['Segment'], df['TotalAmount'], color=['#FF6B6B', '#4ECDC4', '#45B7D1'])
    ax1.set_title('Total Transaction Amount by Customer Segment', fontsize=14, fontweight='bold')
    ax1.set_ylabel('Total Amount ($)', fontsize=12)
    ax1.tick_params(axis='x', rotation=45)
    
    # Add value labels on bars
    for bar in bars1:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                f'${height:,.0f}', ha='center', va='bottom')
    
    # Chart 2: Average Transactions per Customer by Segment
    bars2 = ax2.bar(df['Segment'], df['AvgTransactionsPerCustomer'], color=['#FF6B6B', '#4ECDC4', '#45B7D1'])
    ax2.set_title('Average Transactions per Customer by Segment', fontsize=14, fontweight='bold')
    ax2.set_ylabel('Average Transactions per Customer', fontsize=12)
    ax2.tick_params(axis='x', rotation=45)
    
    # Add value labels on bars
    for bar in bars2:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                f'{height:.1f}', ha='center', va='bottom')
    
    plt.tight_layout()
    
    # Save chart
    output_path = os.path.join('reports', 'visualizations', 'customer_segments.png')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved customer segment chart to {output_path}")


def create_spending_patterns_chart(df):
    """Create customer spending patterns heatmap"""
    plt.figure(figsize=(12, 8))
    
    # Create pivot table for heatmap
    pivot_data = df.pivot_table(
        values='TotalSpent', 
        index='Segment', 
        columns='TransactionType', 
        aggfunc='sum'
    ).fillna(0)
    
    # Create heatmap
    sns.heatmap(pivot_data, annot=True, fmt='.0f', cmap='YlOrRd', cbar_kws={'label': 'Total Spent ($)'})
    plt.title('Customer Spending Patterns by Segment and Transaction Type', fontsize=16, fontweight='bold')
    plt.xlabel('Transaction Type', fontsize=12)
    plt.ylabel('Customer Segment', fontsize=12)
    plt.tight_layout()
    
    # Save chart
    output_path = os.path.join('reports', 'visualizations', 'spending_patterns.png')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved spending patterns chart to {output_path}")


def create_summary_report(data):
    """Create a text summary report"""
    report_lines = []
    report_lines.append("=" * 60)
    report_lines.append("FINANCIAL DATA LAKEHOUSE - SUMMARY REPORT")
    report_lines.append("=" * 60)
    report_lines.append(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report_lines.append("")
    
    if 'daily_summary' in data:
        daily_df = data['daily_summary']
        report_lines.append("DAILY TRANSACTION SUMMARY:")
        report_lines.append(f"- Total days analyzed: {len(daily_df)}")
        report_lines.append(f"- Total transactions: {daily_df['TransactionCount'].sum():,}")
        report_lines.append(f"- Total amount: ${daily_df['TotalAmount'].sum():,.2f}")
        report_lines.append(f"- Average daily transactions: {daily_df['TransactionCount'].mean():.1f}")
        report_lines.append("")
    
    if 'type_analysis' in data:
        type_df = data['type_analysis']
        report_lines.append("TRANSACTION TYPE ANALYSIS:")
        for _, row in type_df.iterrows():
            report_lines.append(f"- {row['TransactionType']}: {row['TransactionCount']:,} transactions (${row['TotalAmount']:,.2f})")
        report_lines.append("")
    
    if 'segment_analysis' in data:
        segment_df = data['segment_analysis']
        report_lines.append("CUSTOMER SEGMENT ANALYSIS:")
        for _, row in segment_df.iterrows():
            report_lines.append(f"- {row['Segment']}: {row['UniqueCustomers']} customers, ${row['TotalAmount']:,.2f} total")
        report_lines.append("")
    
    # Save report
    output_path = os.path.join('reports', 'data_summary.txt')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w') as f:
        f.write('\n'.join(report_lines))
    
    print(f"Saved summary report to {output_path}")
    
    # Also print to console
    print('\n'.join(report_lines))


def main():
    """Main visualization function"""
    print("📊 Starting data visualization...")
    
    # Read Gold layer data
    data = read_gold_data()
    
    if not data:
        print("No Gold layer data found for visualization.")
        return
    
    # Create visualizations
    if 'daily_summary' in data:
        create_daily_transaction_chart(data['daily_summary'])
    
    if 'type_analysis' in data:
        create_transaction_type_chart(data['type_analysis'])
    
    if 'segment_analysis' in data:
        create_customer_segment_chart(data['segment_analysis'])
    
    if 'customer_patterns' in data:
        create_spending_patterns_chart(data['customer_patterns'])
    
    # Create summary report
    create_summary_report(data)
    
    print("✅ Data visualization completed successfully!")


if __name__ == "__main__":
    main() 