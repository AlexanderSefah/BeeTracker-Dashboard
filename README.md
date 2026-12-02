# Bee-Tracker — Light Dashboard

This folder contains the Bee-Tracker Streamlit dashboard and the consolidated SQLite database.

## Open and run in Visual Studio Code

1. Extract the ZIP file.
2. Open **Visual Studio Code**.
3. Choose **File → Open Folder**.
4. Select the inner `BeeTracker_Final_Dashboard` folder (the one containing `app.py` and `bee_tracker_final.db`).
5. In VS Code, choose **Terminal → New Terminal**.
6. In the terminal, install the dependencies (only needed once):

   ```powershell
   py -m pip install -r requirements.txt
   ```

7. Start the dashboard:

   ```powershell
   py -m streamlit run app.py
   ```

The dashboard opens in your web browser at `http://localhost:8501`. Keep the VS Code terminal running while you use it. The Python code and database remain open and editable in VS Code; Streamlit's interface itself is rendered in the browser.

## Files
- `app.py` — dashboard source code
- `bee_tracker_final.db` — consolidated SQLite database
- `requirements.txt` — Python dependencies
- `.streamlit/config.toml` — forces Streamlit's light theme
- `data_inventory.json` — imported dataset inventory

## Data notes
- Dataset sources are kept separate: repository run, paired-test Group 1, and paired-test Group 2.
- The uploaded files did not contain BME280 environmental readings.
- Group 1 and Group 2 were not identified as treatment/control groups in the supplied files.
- The paired comparison is exploratory and does not establish causation or biological replication.
