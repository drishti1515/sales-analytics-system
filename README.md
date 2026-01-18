# Sales Analytics System

A Python-based sales analytics application that processes raw sales data, validates transactions, enriches product data using an external API, and generates comprehensive analytical reports.

---

## Features

- Read and clean sales data with encoding handling
- Validate and filter transactions
- Perform sales analysis (revenue, trends, regions, products, customers)
- Fetch product details from API
- Enrich sales data
- Generate formatted text report
- Save enriched data to file
- Interactive filtering options
- Error handling

---

## Project Structure

```
sales-analytics-system/
│
├── main.py
├── requirements.txt
├── README.md
│
├── data/
│   └── sales_data.txt
│
├── output/
│   └── sales_report.txt
│
├── utils/
│   ├── api_handler.py
│   ├── report_generator.py
│   ├── data_processor.py
│   ├── file_handler.py
│   └── validator.py
```

---

## Setup Instructions

### 1. Clone repository
```
git clone https://github.com/drishti1515/sales-analytics-system
cd sales-analytics-system
```

### 2. Install dependencies
```
pip install -r requirements.txt
```

### 3. Run application
```
python main.py
```

---

## Output Files

- Enriched sales data: `data/enriched_sales_data.txt`
- Sales report: `output/sales_report.txt`

---

## Requirements

- Python 3.8+
- requests library

---

## Author

Drishti Rawat
