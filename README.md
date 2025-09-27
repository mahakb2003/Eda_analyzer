# CSV EDA Analyzer (Flask App)

## Description
CSV EDA Analyzer is a **web application** built using Python and Flask that allows users to **upload any CSV file** and instantly generate an **Exploratory Data Analysis (EDA) report**.  
The app uses `pandas` to handle CSV data and `ydata-profiling` to create an interactive HTML report that provides insights about:

- Missing values
- Column statistics
- Data distributions
- Correlations
- Data types

This tool is perfect for **data exploration**, especially when starting a new dataset.



## Features
- Upload CSV files via a clean web interface
- Automatically generate interactive EDA reports
- Reports include data summaries, distributions, correlations, and more
- Modern and responsive frontend with CSS styling
- Saves uploaded files in `uploads/` and reports in `reports/`

## 6-Step Project Flow
1. **Setup** – Initialize the Flask project and install dependencies: `Flask`, `pandas`, `ydata-profiling`.  
2. **Frontend Design** – Create an HTML page (`upload.html`) with file upload input and submit button. Style with CSS (`style.css`).  
3. **File Upload Handling** – Accept CSV uploads via Flask and save in the `uploads/` folder.  
4. **EDA Report Generation** – Read the CSV with pandas, generate an interactive report using ydata-profiling, and save it in the `reports/` folder.  
5. **Display Report** – Redirect to `/report` route to show the generated HTML report in the browser.  
6. **User Experience** – Add interactive elements, responsive layout, and clear headings for better usability.


## Installation / Setup
**Clone the repository:**
git clone https://github.com/yourusername/python-eda-flask.git

## Python_Projects
│
├── app.py              # Main Flask application
├── templates/
│   └── upload.html     # HTML frontend
├── static/
│   └── style.css       # CSS for frontend styling
├── uploads/            # Folder where uploaded CSV files are saved
├── reports/            # Folder where generated EDA reports are saved
├── requirements.txt    # List of Python dependencies
└── README.md           # Project documentation

#Technologies Used

1.Python

2.Flask – backend web framework

3.pandas – data handling and manipulation

4.ydata-profiling – automated EDA report generation

5.HTML & CSS – frontend interface


#Author
Mahak Bisht
gmail:mahak.bisht2003@gmail.com
