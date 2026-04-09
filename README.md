# 🛒 E-Commerce Sales Analytics using Hadoop and Power BI

![Dashboard Preview](dashboard.png)

## 📌 Overview
In today's digital era, e-commerce platforms generate massive volumes of transactional data every single minute. This project demonstrates an end-to-end Big Data analytics pipeline that ingests a large e-commerce sales dataset, processes and aggregating it using **Hadoop MapReduce**, and visualizes the extracted insights through an interactive **Power BI Dashboard**. 

## 🎯 Problem Statement
Handling raw, millions-of-rows e-commerce data on a standard machine is highly inefficient. Analytical queries like calculating total cross-regional revenue or customer purchasing patterns can crash traditional spreadsheet software. The objective of this project is to solve this bottleneck by building a distributed processing pipeline capable of handling large-scale data and surfacing actionable business insights in an easy-to-digest visual format.

## 🏗️ Architecture & Workflow
1. **Data Ingestion**: Raw dataset (`ecommerce.csv` / `Online Retail.xlsx`) is loaded into the Hadoop Distributed File System (HDFS).
2. **Distributed Processing (Hadoop MapReduce)**:
   - **`mapper.py`**: Reads data line-by-line, filters out invalid/canceled orders, and extracts `<Country, Sales_Amount>` key-value pairs.
   - **`reducer.py`**: Aggregates the emitted mapped values, calculating the total gross revenue per country.
3. **Data Extraction**: The processed data is flushed out from HDFS into a clean `sales_output.csv` file.
4. **Data Visualization**: **Power BI** ingests this processed data to create an interactive dashboard for stakeholders.

## 🛠️ Tech Stack
- **Big Data Computing**: Apache Hadoop, HDFS, Hadoop Streaming
- **Scripting & Processing**: Python (MapReduce scripts), PowerShell (Pipeline Automation)
- **Containerization**: Docker, Docker Compose (for the local Hadoop cluster)
- **Business Intelligence**: Microsoft Power BI

## 📂 Project Structure
```text
📦 E-Commerce Sales Analytics using Hadoop and Power BI
 ┣ 📜 README.md                    # Project Documentation
 ┣ 📜 docker-compose.yml           # Docker config to spin up Hadoop cluster
 ┣ 📜 hadoop.env                   # Hadoop environment variables
 ┣ 📜 mapper.py                    # Python Map script
 ┣ 📜 reducer.py                   # Python Reduce script
 ┣ 📜 run_pipeline.ps1             # PowerShell script to automate the full workflow
 ┣ 📜 kpi_summary.txt              # Text summary of KPIs and Executive insights
 ┣ 📜 ecommerce.csv                # Raw, unstructured dataset
 ┣ 📜 sales_output.csv             # Processed Hadoop output file
 ┗ 📊 Ecommerce Dashboard.pbix     # Interactive Power BI presentation file
```

## ✨ Key Features
- **Scalable Big Data Processing**: Deployed a fully functional multi-container Hadoop cluster locally using Docker to simulate a real-world big data environment.
- **Fail-safe MapReduce Scripts**: Custom Python scripts built with structural integrity, capable of skipping corrupted/missing CSV rows without crashing the pipeline.
- **Complete Automation**: A unified `run_pipeline.ps1` script that acts as an orchestrator, turning a multi-step cluster submission process into a single-click action.

## 📈 Dashboard Insights & KPIs Generated
The subsequent Power BI report transforms the raw numbers into dynamic visual indicators:
- **Total Revenue (Global)**: Cumulative calculation of all successful transactions.
- **Top Performing Regions**: Identification of primary and secondary global markets (e.g., UK, Germany, EIRE) based on sales volume.
- **Average Order Value & Volume Trends**: Understand macro purchasing behaviors.
- **Regional Heatmaps**: Visual distribution tracking geographic revenue generation.

## 🚀 Local Setup & Execution

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop) installed and running.
- [Power BI Desktop](https://powerbi.microsoft.com/desktop/) installed.
- PowerShell (Windows).

### Steps to Run
1. **Clone the Repository**
   ```bash
   git clone https://github.com/yourusername/ecommerce-hadoop-analytics.git
   cd ecommerce-hadoop-analytics
   ```

2. **Run the Automated Pipeline**
   Execute the PowerShell script. This will start the Docker containers, copy the CSV to HDFS, run MapReduce, and export the results.
   ```powershell
   ./run_pipeline.ps1
   ```
   *(Wait for the process to complete. You will see "Pipeline finished!" when done).*

3. **View the Dashboard**
   - Open `Ecommerce Dashboard.pbix` in Power BI.
   - Click the **Refresh** button on the Home tab to load the freshly generated `sales_output.csv` metrics.

---

## 👩‍💻 Author
**Srushti Nagpure**
