# PrimeTrade Analysis 🚀

A comprehensive data-driven analysis of Bitcoin trader performance in relation to market sentiment.

## 📊 Overview
This project examines the relationship between the **Bitcoin Fear & Greed Index** and actual trader performance. By merging sentiment data with historical trading records, we uncover how market psychological states (Extreme Fear vs. Extreme Greed) correlate with metrics like Profit and Loss (PnL), Win Rate, and Leverage usage.

## 🔑 Key Features
- **Data Integration**: Merges sentiment indices with real-time trader performance datasets.
- **Performance Metrics**: Calculates Win Rate, Total PnL, and Average Leverage across different sentiment categories.
- **Visual Analytics**: Generates clear insights via:
  - PnL vs. Sentiment distribution.
  - Win Rate trends across fear/greed levels.
  - Scatter plots of trader value vs. performance.
- **Automated Pipeline**: Python scripts for data downloading, inspection, and analysis.

## 📁 Project Structure
- `analyze_data.py`: The core engine that cleans data and calculates metrics.
- `download_data.py`: Utility to fetch the latest datasets.
- `inspect_data.py`: Initial data exploration and validation.
- `analysis_report.md`: Detailed findings and conclusions from the study.
- `fear_greed_index.csv`: Historical sentiment data.
- `historical_data.csv`: Historical trader performance data.
- `/plots`: Visualizations (PnL, Win Rate, etc.).

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Pandas
- Matplotlib
- Seaborn

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/shivamyadavaiml/primetrade-analysis.git
   ```
2. Install dependencies:
   ```bash
   pip install pandas matplotlib seaborn
   ```

### Running the Analysis
To generate the latest report and plots, run:
```bash
python analyze_data.py
```

## 📈 Insights Preview
The analysis highlights how "Extreme Fear" periods often present different trading dynamics compared to "Extreme Greed" phases, helping traders understand the psychological landscape of the market.

---
*Created as part of the PrimeTrade Analysis project.*
