# 📈 Sales Forecasting & Inventory Optimization App

A complete **Data Science + Business Application** built using **Python, Streamlit, and Prophet** that helps businesses:

* Forecast future sales 📊
* Optimize inventory levels 📦
* Reduce stockouts and overstocking 🚀


## 🚀 Features

* 📂 Upload your own sales dataset (CSV)
* 📊 Product-wise sales forecasting
* 📅 Adjustable forecast horizon (7–90 days)
* 📈 Interactive time series visualization
* 📦 Inventory optimization (Reorder Point calculation)
* ⚡ Simple and clean Streamlit UI


## 🛠️ Tech Stack

* **Python**
* **Pandas** – Data manipulation
* **Prophet** – Time series forecasting
* **Streamlit** – Web UI


## 📁 Project Structure

```
sales-forecast-inventory/
│
├── sales_forecast_inventory.py   # Main Streamlit app
├── sales_data.csv                # Sample dataset
├── requirements.txt              # Dependencies
└── README.md                    # Project documentation
```


## 📊 Sample Dataset

Create a file named `sales_data.csv`:

```
Date,Product,Sales
2025-01-01,Product A,20
2025-01-02,Product A,25
2025-01-03,Product A,22
2025-01-01,Product B,15
2025-01-02,Product B,18
2025-01-03,Product B,20
```


## ⚙️ Installation

### 1. Clone the repository

```
git clone https://github.com/your-username/sales-forecast-inventory.git
cd sales-forecast-inventory
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

Or install manually:

```
pip install pandas prophet streamlit
```


## ▶️ Run the Application

```
streamlit run sales_forecast_inventory.py
```


## 🧠 How It Works

### 🔹 Sales Forecasting

* Uses **Facebook Prophet** model
* Converts data into time-series format (`ds`, `y`)
* Predicts future sales trends

### 🔹 Inventory Optimization

* Calculates:

```
Reorder Point = Average Daily Sales × Safety Stock Days
```

* Helps decide when to restock inventory


## 📸 UI Overview

* Upload dataset
* Select product
* Choose forecast duration
* Adjust safety stock days
* View forecast graph and inventory recommendations


## 📌 Example Output

* 📈 Forecast graph of future sales
* 📦 Suggested reorder point
* 📊 Average daily sales insights


## 📦 requirements.txt

```
pandas
prophet
streamlit
```


## 🚀 Future Improvements

* Multi-product forecasting
* Stock-out prediction alerts
* EOQ (Economic Order Quantity) calculation
* Database integration (MySQL / MongoDB)
* Deployment on cloud (AWS / Streamlit Cloud)


## 🤝 Contributing

Contributions are welcome!
Feel free to fork this repo and submit a pull request.


## 📜 License

This project is licensed under the **MIT License**.


## 💡 Author

Pratham Dodhiwala

* GitHub: https://github.com/PrathamDodhiwala


## ⭐ If you like this project

Give it a ⭐ on GitHub and share it!

