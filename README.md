# 📊 Sales Data Automation (PFA Project)

A modern, lightweight web application built with Python and Flask that automates the processing and analysis of sales data from CSV files. 

## ✨ Features
* **File Upload:** Simple drag-and-drop or click-to-upload interface for `ventes.csv` files.
* **Automated Calculations:** Uses Pandas to automatically calculate:
  * **CA Brut (Gross Revenue):** `Price × Quantity`
  * **CA Net (Net Revenue):** Applies the percentage discount (`Remise`).
  * **TVA (VAT):** Calculates a 20% tax on the Net Revenue.
* **Instant Analytics:** Instantly displays the Total Company Revenue and identifies the ID of the top-performing product.
* **Data Visualization:** Automatically generates a Matplotlib bar chart to visualize the Net Revenue per Product.
* **File Export:** Generates and allows the download of a new `resultats.csv` file containing the original data plus all the newly calculated columns.
* **History Management:** Keeps track of previously processed files with the ability to view, download, or clear the history.

## 🛠️ Technology Stack
* **Backend:** Python, Flask, Werkzeug
* **Data Processing:** Pandas
* **Data Visualization:** Matplotlib
* **Frontend:** HTML5, CSS3 (Custom responsive UI with background imaging)

## 📂 Project Structure
```text
project-pfa/
├── app.py                # Main Flask application
├── templates/
│   └── index.html        # Main upload interface
├── static/
│   ├── bg.jpg            # Application background image
│   └── chart.png         # Dynamically generated sales chart
├── uploads/              # Temporarily stores uploaded CSVs
└── results/              # Stores processed output CSVs
