# CS-117 Open-Ended Lab Report: Campus Computer Lab Help Desk

## 1. Design and why I chose it
I kept every part small and simple so it works reliably. The page is plain HTML plus one stylesheet (no frameworks). Data lives in one SQLite table because SQLite needs no server. The estimator is one Python file using a validation function and a loop. I chose "simple and working" over "large and broken", as the lab brief asks.

## 2. Browser evidence (200 and 404)
- **200 OK:** `index.html` (and `styles.css`) loaded successfully. ![Network panel showing 200 and 404](Screenshots/screenshot_network.png)
- **404 Not Found:** `logo-missing.png`, which I referenced on purpose and did not create. ![Network panel showing 200 and 404](Screenshots/screenshot_network.png)
- **Why 404 does not mean the server is down:** the server answered the request, which is why it could send a status code at all. It only reported that this one file does not exist. If the server were down, the browser would show a connection error and get no HTTP status.

## 3. Data cleaning decisions and query results
| Problem | Decision | Reason |
|---|---|---|
| `" desktop "` has extra spaces | Trimmed spaces | Spaces make the same value look different to SQL |
| `LAPTOP`, `printer`, `active` | Standardised to Title Case (Laptop, Printer, Active) | Consistent grouping and filtering |
| D203 appears twice; one row has a missing status | Kept the row with status `Repair`, deleted the duplicate | IDs must be unique; the kept row is complete |
| Missing status in the duplicate | Not guessed; removed with the duplicate | Inventing a value could be wrong |

Imported `devices_clean.csv` into `devices.db` (table `devices`, `device_id` as primary key).

| Query | Question | Result |
|---|---|---|
| Q1 | Which devices need repair? | D203 Printer (Lab A), D206 Desktop (Bilal) |
| Q2 | How many devices of each type? | Laptop 2, Desktop 2, Router 1, Printer 1 |
| Q3 | Which devices are active and who has them? | D201 Laptop (Ali), D204 Laptop (Hina), D202 Desktop (Sara) |

![Query result](Screenshots/query_q1.png)

## 4. Program test cases
| Test | Input | Predicted | Actual |
|---|---|---|---|
| Normal | 2 files: 100 MB, 200 MB; 1 GB storage; 50 Mbps; 2 copies | Total 300 MB; 600 MB needed; time = 600x8/50 = 96 s; fits | Total 300 MB; 96.0 s (1 min 36 s); fits |
| Invalid | File size entered as -5, then abc, then 0 | Each rejected and asked again | All three rejected, then 100 accepted |

![Estimator tests](Screenshots/test_estimator.png)

Own feature: number of backup copies, plus a warning when less than 10% of storage would remain.

## 5. Cloud and virtual machine plan
- **Stay local:** original device records and student-sensitive data (full control, works offline).
- **Go to the cloud:** a backup copy of the records, e.g. cloud storage such as Google Drive (**SaaS**) or object storage (**IaaS**).
- **Run in a VM:** a Linux virtual machine (**IaaS**) to try Linux tools safely without touching lab computers. A hosted help desk page on GitHub Pages would be **PaaS/SaaS**-style hosting.
- **Sharing test:** shared one fictional file as view-only, then removed access.
![View-only share](Screenshots/share_view_only.png)

![Access removed](Screenshots/share_removed.png)

| Risk | Way to reduce it |
|---|---|
| Unauthorised access to shared files | Use view-only links, share with named people, remove access when done |
| Data loss or accidental deletion | Keep a local copy plus the cloud backup; use version history |
| Internet outage or cloud service downtime | Keep the local copy and a documented restore procedure |

## 6. One problem, solution and improvement

**Problem:** When I tried to start the web server with `python -m http.server 8000`, PowerShell said "Python was not found" and pointed to the Microsoft Store. Python was not installed in a way that the terminal could find. Later, I also got a 304 status instead of a 200 for the page in the Network panel, because the browser reused its saved copy.

**How I solved it:** I installed Python from python.org using the standalone installer and checked it with `py --version`. After that, `python -m http.server 8000` worked, but only after I fixed a typing mistake (a full stop after 8000) and ran it from inside the helpdesk folder. For the 304, I ticked "Disable cache" in the Network tab and refreshed, which gave a fresh 200.

**What I would improve:** I would check the tools (Python, Git) before starting the lab and add a "How to run" section to the README with the exact commands. I would also make the help desk page save problem reports into the database instead of only showing instructions.
