# 📊 ETL Pipeline - Stock Data Processing

Professional ETL (Extract, Transform, Load) pipeline built with Python for processing NVIDIA stock market data. Features modular architecture, comprehensive logging, and automated data quality checks.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Pandas](https://img.shields.io/badge/Pandas-2.1-green)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-red)

---

## 🎯 Features

- ✅ **Modular Design** - Separate extract, transform, and load modules
- ✅ **Data Quality Checks** - Null detection, duplicate removal, data validation
- ✅ **Technical Indicators** - SMA (20, 50), Daily Returns, Volatility calculations
- ✅ **Comprehensive Logging** - Track every step of the pipeline
- ✅ **Config Management** - YAML-based configuration for easy customization
- ✅ **Database Integration** - SQLite storage with verification

---

## 🏗️ Architecture
```
Extract (CSV) → Transform (Clean + Enrich) → Load (SQLite + CSV)
                          ↓
                    Logger (Track Everything)
```

---

## 📁 Project Structure
```
project_1_etl_pipeline/
├── src/
│   ├── extract.py       # Data extraction module
│   ├── transform.py     # Data transformation & enrichment
│   ├── load.py          # Database loading module
│   └── logger.py        # Logging system
├── config/
│   └── config.yaml      # Pipeline configuration
├── data/
│   ├── raw/             # Raw source data
│   └── processed/       # Cleaned output data
├── database/
│   └── stocks.db        # SQLite database
├── logs/
│   └── etl_pipeline.log # Pipeline execution logs
├── main.py              # Main pipeline orchestrator
└── requirements.txt     # Python dependencies
```

---

## 🚀 Quick Start

### 1. Clone & Setup
```bash
# Clone repository
git clone https://github.com/engofs0120/etl-pipeline-stock-data.git
cd project_1_etl_pipeline

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Pipeline
```bash
python main.py
```

### 3. Verify Results
```bash
# Check database
python check_database.py

# View logs
cat logs/etl_pipeline.log
```

---

## 📊 Data Flow

| Stage | Input | Output | Operations |
|-------|-------|--------|-----------|
| **Extract** | `NVDA.csv` | DataFrame | Read CSV, validate structure |
| **Transform** | Raw DataFrame | Enriched DataFrame | Remove nulls/duplicates, calculate indicators |
| **Load** | Enriched DataFrame | `stocks.db` + CSV | Write to SQLite, save processed CSV |

---

## 🔧 Technical Indicators

- **SMA (Simple Moving Average)**: 20-day and 50-day periods
- **Daily Return**: Percentage change in closing price
- **Volatility**: 20-day rolling standard deviation
- **Price Change**: Absolute and percentage daily changes

---

## 📈 Sample Output
```
============================================================
🚀 ETL PIPELINE BAŞLIYOR
============================================================

📥 ADIM 1: EXTRACT (Veri Çekme)
✅ Veri başarıyla okundu: 1006 satır, 7 sütun

🔄 ADIM 2: TRANSFORM (Veri Dönüştürme)
✅ Günlük getiri hesaplandı
✅ SMA_20 hesaplandı
✅ SMA_50 hesaplandı
✅ Volatilite hesaplandı

💾 ADIM 3: LOAD (Veri Yükleme)
✅ 1006 satır 'stock_prices' tablosuna yüklendi

============================================================
✅ ETL PIPELINE BAŞARIYLA TAMAMLANDI!
============================================================
```

---

## 🛠️ Technologies Used

- **Python 3.13** - Core language
- **Pandas** - Data manipulation and analysis
- **SQLAlchemy** - Database ORM and connectivity
- **PyYAML** - Configuration management
- **SQLite** - Lightweight database storage

---

## 📝 Configuration

Edit `config/config.yaml` to customize:
```yaml
paths:
  raw_data: "data/raw/NVDA.csv"
  processed_data: "data/processed/nvda_processed.csv"
  database: "database/stocks.db"

technical_indicators:
  sma_periods: [20, 50]
  calculate_returns: true
```

---

## 🔍 Data Quality Checks

- ✅ Null value detection and removal
- ✅ Duplicate date detection
- ✅ Minimum volume thresholds
- ✅ Date format validation

---

## 🚧 Future Enhancements

- [ ] Apache Airflow integration for scheduling
- [ ] Additional technical indicators (RSI, MACD, Bollinger Bands)
- [ ] REST API for data access
- [ ] Real-time data ingestion
- [ ] PostgreSQL support
- [ ] Docker containerization
- [ ] Unit tests and CI/CD

---

## 👤 Author

**[Senin Adın]**
- Data Engineer
- Portfolio: [LinkedIn/GitHub URL]

---

## 📄 License

This project is part of a data engineering portfolio.

---

## 🙏 Acknowledgments

- Data Source: NVIDIA Stock Historical Data (2020-2023)
- Built as part of data engineering portfolio projects