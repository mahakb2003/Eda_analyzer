from flask import Flask, request, render_template, redirect, url_for
import pandas as pd
from ydata_profiling import ProfileReport
import os

# Initialize Flask app
app = Flask(__name__)

# Folders for uploads and reports
UPLOAD_FOLDER = "uploads"
REPORT_FOLDER = "reports"

# Create folders if they don't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["REPORT_FOLDER"] = REPORT_FOLDER

# Home route to upload CSV
@app.route("/", methods=["GET", "POST"])
def upload_file():
    if request.method == "POST":
        # Check if a file is submitted
        if "file" not in request.files:
            return "No file part!"
        file = request.files["file"]
        if file.filename == "":
            return "No selected file!"

        # Save the uploaded file
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)
        print(f"File saved at: {filepath}")

        # Read CSV into pandas DataFrame
        try:
            df = pd.read_csv(filepath)
            print("CSV read successfully")
        except Exception as e:
            return f"Error reading CSV: {e}"

        # Generate EDA report
        try:
            profile = ProfileReport(df, title="EDA Report", explorative=True)
            report_path = os.path.join(app.config["REPORT_FOLDER"], "eda_report.html")
            profile.to_file(report_path)
            print(f"Report saved at: {report_path}")
        except Exception as e:
            return f"Error generating report: {e}"

        # Redirect to report page
        return redirect(url_for("show_report"))

    # For GET request, show upload form
    return render_template("upload.html")

# Route to show generated report
@app.route("/report")
def show_report():
    report_file = os.path.join(app.config["REPORT_FOLDER"], "eda_report.html")
    if not os.path.exists(report_file):
        return "Report not found. Make sure CSV was uploaded."
    with open(report_file, "r", encoding="utf-8") as f:
        html_content = f.read()
    return html_content

# Run Flask ap
if __name__ == "__main__":
    app.run(debug=True)

