# SmartOS Project Report

## 1. Objective
To build an integrated simulator that demonstrates how an operating system
allocates CPU time, memory and disk access, and checks whether resource
allocation is safe from deadlock.

## 2. Problem statement
Operating-system algorithms are often studied independently. SmartOS combines
four resource-management areas in one application and provides measurable
outputs so that algorithms can be compared using common inputs.

## 3. System design
The Streamlit interface calls reusable Python functions in the `modules`
package. Each module validates its input and returns structured results.
The reporting layer writes timestamped JSON files and an activity log.

## 4. Algorithms
- FCFS: processes execute in arrival order.
- SJF: the shortest available burst is selected.
- Priority: the smallest numeric priority is selected first.
- Round Robin: each ready process receives at most one time quantum per turn.
- First/Best/Worst Fit: memory blocks are selected by the corresponding fit rule.
- Banker's algorithm: repeatedly grants a simulated completion to a process whose
  remaining need can be met by currently available resources.
- FCFS/SSTF/SCAN/C-SCAN: disk requests are ordered using four head-scheduling rules.

## 5. Performance measures
CPU waiting time = turnaround time − burst time.
CPU turnaround time = completion time − arrival time.
Disk head movement = sum of absolute differences between consecutive head positions.
Memory results report the selected block and its remaining capacity.

## 6. Testing
Automated tests cover normal scheduling, invalid CPU burst, memory allocation,
a known safe Banker's example, disk scheduling, and out-of-range disk requests.
Run them with `python -m unittest discover -s tests -v`.

## 7. Limitations
This is an educational simulator, not a real kernel or hardware resource manager.
SJF and Priority are non-preemptive. Disk SCAN/C-SCAN include travel to disk
boundaries, which is reflected in total movement. The dashboard's Banker's
example is currently predefined.

## 8. Conclusion
SmartOS integrates multiple core OS resource-management concepts in a single
runnable application. It produces structured outputs, logs activity and
supports repeatable testing and classroom demonstration.
