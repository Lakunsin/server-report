
# Server Report — Python Cloud Automation

## Project Overview

This project is a Python-based cloud infrastructure
automation tool that analyzes server inventory data,
identifies missing owner tags, monitors CPU utilization,
and generates a CSV report of servers requiring attention.

The project was developed as part of my Cloud Computing
training at TS Academy.

## Project Objectives

- Read and process server inventory data from a JSON file.
- Count running and stopped servers.
- Identify servers with missing owner tags.
- Flag servers with CPU utilization of 80% or more.
- Generate a CSV report of flagged servers.
- Handle missing input files gracefully.

## Technologies Used

- Python 3
- JSON
- CSV
- Visual Studio Code
- Git and GitHub

## Python Concepts Applied

- Variables and data types
- Lists and dictionaries
- Nested dictionaries
- Conditional statements
- For loops
- Functions and parameters
- Exception handling
- List comprehension
- File handling
- Python standard library modules

## Project Structure

```text
server-report/
├── inventory.py
├── servers.json
├── report.csv
├── README.md
└── screenshots/
    ├── missing-file-test.png
    ├── successful-execution.png
    └── csv-report.png
```

## Functions

| Function | Description |
|---|---|
| `load_servers()` | Loads server inventory from JSON and handles missing files. |
| `count_status()` | Counts running and stopped servers. |
| `find_missing_owners()` | Identifies servers without owner tags. |
| `find_high_cpu()` | Flags servers with CPU usage of 80% or more. |
| `save_report()` | Exports flagged servers to a CSV file. |

## How to Run

### Prerequisites

- Python 3.10 or newer
- No external Python packages required

### Execution

Open a terminal inside the project directory and run:

```bash
python inventory.py
```

Alternatively, open `inventory.py` in VS Code and click
the Run Python File button.

## Results

```text
Servers: 7
Running: 5
Stopped: 2
Missing owner tag: web-03, cache-01
High CPU (80%+): web-01, cache-01
Report saved to report.csv
```

### Generated CSV Report

| Name | Environment | Status | CPU |
|---|---|---|---:|
| web-01 | prod | running | 91 |
| cache-01 | prod | running | 83 |

## Testing and Validation

The following tests were successfully completed:

- Server inventory loading
- Running and stopped server count
- Missing owner tag detection
- High CPU usage detection
- CSV report generation
- Missing input file error handling

## Screenshots

### Successful Execution

![Successful Execution](Screenshots/Successful-execution.png)

### Generated CSV Report

![CSV Report](Screenshots/CSV-report.png)

### Missing File Error Handling

![Missing File Test](Screenshots/Missing-file-test.png)

## Real-World Applications

This project demonstrates foundational automation skills
applicable to:

- Cloud infrastructure monitoring
- Resource inventory management
- Cloud governance and compliance
- Resource tagging audits
- Infrastructure performance monitoring
- IT operations and reporting

## Lessons Learned

Through this project, I gained practical experience
in processing structured data, writing reusable Python
functions, implementing exception handling, and
automating infrastructure reporting.

## Author

Kay

Cloud Computing | Cybersecurity | Python Automation

Developed as part of my Cloud Computing learning journey
at TS Academy.
