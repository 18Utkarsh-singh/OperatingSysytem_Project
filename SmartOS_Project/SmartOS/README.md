# SmartOS — Integrated OS Resource Management Simulator

A single Streamlit application demonstrating CPU scheduling, memory allocation,
deadlock avoidance, disk scheduling, reporting, and activity logging.

## Requirements
- Python 3.10 or newer
- Windows, macOS, or Linux

## Run on Windows (VS Code / PowerShell)
```powershell
cd SmartOS
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run main.py
```
If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## Run on Linux/macOS
```bash
cd SmartOS
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run main.py
```

## Tests
```bash
python -m unittest discover -s tests -v
```

## Modules and algorithms
- CPU: FCFS, non-preemptive SJF, non-preemptive Priority, Round Robin.
- Memory: First Fit, Best Fit, Worst Fit.
- Deadlock: Banker's safety algorithm.
- Disk: FCFS, SSTF, SCAN, C-SCAN.
- Reports: timestamped JSON files under `outputs/reports/`.
- Logging: `logs/activity.log`.

## Sample data
See `data/sample_input.json`. The dashboard starts with representative CPU and
disk examples; memory values can be pasted into the relevant fields. Banker's
algorithm uses the classic five-process, three-resource example.

## Output measures
- CPU: completion time, turnaround time, waiting time, averages.
- Memory: allocated block and remaining block capacity.
- Deadlock: safe/unsafe state, safe sequence, need matrix.
- Disk: seek sequence and total head movement.

## Bash integration
A small launcher is provided as `run.sh` for Linux/macOS/Git Bash:
```bash
chmod +x run.sh
./run.sh
```

## Evidence to capture for submission
Run the dashboard and capture screenshots of:
1. Overview dashboard
2. CPU scheduling results and averages
3. Memory allocation result table
4. Banker's safe sequence
5. Disk scheduling comparison
6. Reports page showing generated JSON and activity log

Place your actual screenshots in `screenshots/`. Do not submit placeholder images as execution evidence.
