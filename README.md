# EcoLedger

CLI personal carbon tracker built in Python.  
Track your travel, food, and energy carbon footprint, view averages, and get achievements.

---

## Features
- Track travel, food, and energy carbon footprint
- View weekly (7-day) or monthly (30-day) averages
- Check daily streaks and achievements
- Export logs to CSV
- Modern CLI commands via Typer

---

## Installation
```bash
git clone https://github.com/Amps-Ow3n/ecoledger.git
cd ecoledger
python -m venv venv
venv\Scripts\activate
pip install -e .

ecoledger add to add new log entry
ecoledger summary to view summary report
ecoledger average 7 to view 7 day average 
ecoledger average 30 to view 30 day average 

ecoledger export to export to csv
ecoledger streak to check streaks
ecoledger badges to check achievement badges

## conclusion
Feel free to fork and submit pull requests. Please follow the contribution guidelines.

## Solve `setuptools` Issue & Add Typer

If `setuptools` shows “could not be resolved,” you likely need to **install it in your venv**:

```bash
pip install --upgrade setuptools

### From PyPI

```bash
pip install ecoledger