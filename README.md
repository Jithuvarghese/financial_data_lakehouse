# Financial Transaction Data Lakehouse Simulation

A comprehensive data lakehouse solution demonstrating robust ETL/ELT pipelines, data modeling, and incremental data loading using modern data engineering practices. This project simulates a financial transaction processing system with Bronze, Silver, and Gold layers.

## 🏗️ Architecture Overview

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Landing Zone  │───▶│   Bronze Layer  │───▶│   Silver Layer  │───▶│   Gold Layer    │
│   (Raw CSV)     │    │   (Raw Data)    │    │   (Cleansed)    │    │   (Analytics)   │
└─────────────────┘    └─────────────────┘    └─────────────────┘    └─────────────────┘
```

### Data Flow
1. **Landing Zone**: Raw CSV files (transactions, customer demographics)
2. **Bronze Layer**: Raw data storage with metadata tracking
3. **Silver Layer**: Data quality checks, cleansing, and enrichment
4. **Gold Layer**: Business aggregations and analytics

## 🚀 Key Features

- **Incremental Data Processing**: Handles new and updated records efficiently
- **Data Quality Checks**: Duplicate removal, null handling, validation
- **Data Enrichment**: Customer demographics integration
- **Business Analytics**: Daily summaries, customer patterns, segment analysis
- **Visualization**: Automated chart generation and reporting
- **Orchestration**: End-to-end pipeline automation

## 📊 Sample Insights

From the latest run:
- **Total Transactions**: 600
- **Total Value**: $303,272.92
- **Transaction Types**: Deposit (23%), Purchase (26%), Transfer (26%), Withdrawal (25%)
- **Customer Segments**: Corporate (34 customers), Retail (32 customers), SMB (34 customers)

## 🛠️ Setup Instructions

### Prerequisites
- Python 3.8+
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd financial_data_lakehouse
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation**
   ```bash
   python src/data_generation.py
   ```

## 📁 Project Structure

```
financial_data_lakehouse/
├── config/
│   └── settings.py              # Configuration variables
├── data/
│   ├── landing_zone/            # Raw incoming files
│   ├── bronze/                  # Raw data storage
│   ├── silver/                  # Cleaned & transformed data
│   ├── gold/                    # Analytics & aggregations
│   └── temp/                    # Temporary files
├── src/
│   ├── data_generation.py       # Synthetic data generation
│   ├── bronze_layer.py          # Data ingestion
│   ├── silver_layer.py          # Data transformation
│   ├── gold_layer.py            # Data aggregation
│   └── visualization.py         # Charts and reporting
├── orchestration/
│   └── run_pipeline.py          # End-to-end orchestration
├── reports/
│   ├── visualizations/          # Generated charts
│   └── data_summary.txt         # Summary reports
└── requirements.txt             # Python dependencies
```

## 🎯 Usage

### Quick Start
Run the complete pipeline:
```bash
python orchestration/run_pipeline.py
```

### Individual Components

1. **Generate Data**
   ```bash
   python src/data_generation.py
   ```

2. **Bronze Layer (Ingestion)**
   ```bash
   python src/bronze_layer.py
   ```

3. **Silver Layer (Transformation)**
   ```bash
   python src/silver_layer.py
   ```

4. **Gold Layer (Analytics)**
   ```bash
   python src/gold_layer.py
   ```

5. **Visualization**
   ```bash
   python src/visualization.py
   ```

### Incremental Processing
Generate new data and run the full pipeline:
```bash
python orchestration/run_pipeline.py --incremental
```

## 📈 Data Quality Features

### Bronze Layer
- Raw data ingestion with metadata tracking
- File archiving after processing
- Incremental append capabilities

### Silver Layer
- **Data Quality Checks**:
  - Duplicate removal
  - Null value handling
  - Status validation
  - Amount normalization
- **Data Standardization**:
  - Text field normalization
  - Currency name mapping
  - Case standardization
- **Data Enrichment**:
  - Customer demographics integration
  - Segment classification

### Gold Layer
- **Daily Transaction Summaries**
- **Customer Spending Patterns**
- **Transaction Type Analysis**
- **Customer Segment Analysis**

## 📊 Visualization Outputs

The system generates several visualizations:
- Daily transaction volume trends
- Transaction type distribution (pie chart)
- Customer segment analysis (bar charts)
- Spending patterns heatmap

All charts are saved to `reports/visualizations/` in high-resolution PNG format.

## 🔧 Configuration

Key configuration variables in `config/settings.py`:
- Data paths for all layers
- File naming conventions
- Processing parameters

## 🧪 Testing

Run individual layer tests:
```bash
python src/bronze_layer.py
python src/silver_layer.py
python src/gold_layer.py
```

## 📋 Data Schema

### Transaction Data
- `TransactionID`: Unique identifier
- `TransactionDateTime`: Timestamp
- `CustomerID`: Customer reference
- `AccountID`: Account number
- `TransactionType`: Type of transaction
- `Amount`: Transaction amount
- `Currency`: Currency code
- `MerchantName`: Merchant information
- `Location`: Transaction location
- `Status`: Transaction status

### Customer Demographics
- `CustomerID`: Unique identifier
- `CustomerName`: Customer name
- `Segment`: Customer segment (Retail/Corporate/SMB)

## 🚀 Production Considerations

This project demonstrates concepts that would map to production environments:

### Azure Cloud Mapping
- **Bronze Layer** → Azure Data Lake Storage Gen2
- **Silver Layer** → Azure Databricks (Delta Lake)
- **Gold Layer** → Azure Synapse Analytics
- **Orchestration** → Azure Data Factory

### Scalability Features
- Incremental processing capabilities
- Metadata tracking for audit trails
- Modular architecture for easy scaling
- Configurable data quality rules

## 📚 Learning Objectives

This project demonstrates:
- **Data Lakehouse Architecture**: Bronze-Silver-Gold pattern
- **ETL/ELT Pipelines**: Data transformation workflows
- **Data Quality Management**: Validation and cleansing
- **Incremental Processing**: Efficient data updates
- **Business Intelligence**: Analytics and reporting
- **Data Orchestration**: Pipeline automation

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is for educational and demonstration purposes.

## 📞 Support

For questions or issues, please open an issue in the repository.

---

**Built with ❤️ for Data Engineering Excellence** 