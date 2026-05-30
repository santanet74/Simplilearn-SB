# E-Commerce Order Analytics Dashboard

This repository contains a Python application that generates synthetic e-commerce order data, analyzes customer spending, product popularity, and category profitability, and provides an interactive dashboard using Streamlit.

## Features

- Generates up to 1000 synthetic order records.
- Uses Python built-in data structures: lists, tuples, dictionaries, and sets.
- Classifies customers into segments based on total spending.
- Analyzes frequently purchased products and most profitable categories.
- Provides an interactive Streamlit dashboard.
- Allows exporting order data to an Excel spreadsheet.

## Setup Instructions

1. Open a terminal in the repository folder.
2. Install dependencies using the Python executable from your configured environment:

```powershell
C:/Users/bsantosh/AppData/Roaming/uv/python/cpython-3.14.5-windows-x86_64-none/python.exe -m pip install --break-system-packages -r requirements.txt
```

3. Run the dashboard with the same Python interpreter:

```powershell
C:/Users/bsantosh/AppData/Roaming/uv/python/cpython-3.14.5-windows-x86_64-none/python.exe -m streamlit run app.py --server.headless true
```

4. Open the browser at:

```bash
http://localhost:8501
```

> If you want, you can also use `py -m pip install -r requirements.txt` and `py -m streamlit run app.py` if `py` is available on your system.

## GitHub Setup

This project is currently local only. To push it to GitHub, first install Git for Windows from https://git-scm.com/download/win if it is not already installed.

Then run these commands from the repository folder:

```powershell
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/<your_username>/<your_repository>.git
git push -u origin main
```

Replace `<your_username>` and `<your_repository>` with your GitHub account and repository name.

If you prefer, you can also connect the folder using GitHub Desktop or VS Code source control once Git is installed.

## How to Use

- Use the sidebar slider to choose the number of synthetic orders to generate.
- Review summary metrics, top products, and category revenue.
- Use the download button to export the generated orders to Excel.
- Expand the raw records section to inspect all order details.

## Notes for Analysts

- The dataset is synthetic and useful for testing analysis pipelines.
- Customer segments are created using spending thresholds:
  - Platinum: $3000+ total spending
  - Gold: $2000 - $2999
  - Silver: $1000 - $1999
  - Bronze: less than $1000

- Product frequency is calculated by summing the quantity sold per product.
- Category profit is aggregated from the `Total Price` of each order.
