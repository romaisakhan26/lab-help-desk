# Campus Computer Lab Help Desk (CS-117 Open-Ended Lab)

A small help desk solution for a university computer lab (fictional data only).

## Files
- `index.html`, `styles.css` - help desk web page
- `devices_raw.csv`, `devices_clean.csv`, `devices.db`, `queries.sql` - device records and SQL queries
- `backup_estimator.py` - backup size/time estimator
- `report.md` - lab report

## How to run
- Web page: `python -m http.server 8000`, then open http://localhost:8000
- Backup estimator: `python backup_estimator.py`
- Queries: open `devices.db` in DB Browser for SQLite and run `queries.sql`
