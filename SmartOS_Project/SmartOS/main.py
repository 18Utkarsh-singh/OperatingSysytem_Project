import streamlit as st
import pandas as pd
from modules.scheduling import run_scheduling
from modules.memory import allocate_memory
from modules.deadlock import bankers_algorithm
from modules.disk_scheduling import run_disk_scheduling
from modules.reporting import save_json_report, save_activity

st.set_page_config(page_title="SmartOS Simulator", page_icon="💻", layout="wide")
st.title("💻 SmartOS — Integrated OS Resource Management Simulator")
st.caption("CPU scheduling • Memory allocation • Deadlock avoidance • Disk scheduling • Performance reporting")

with st.sidebar:
    st.header("Navigation")
    page = st.radio("Choose module", ["Overview", "CPU Scheduling", "Memory Management",
                                      "Deadlock Avoidance", "Disk Scheduling", "Reports"])

if page == "Overview":
    st.subheader("Project dashboard")
    cols = st.columns(4)
    for c, title, value in zip(cols, ["CPU algorithms", "Memory strategies", "Deadlock", "Disk algorithms"],
                               ["4", "3", "Banker's", "4"]):
        c.metric(title, value)
    st.markdown("""
    ### What this application does
    - Simulates common operating-system resource-management algorithms.
    - Calculates performance measures and displays comparison tables.
    - Validates user input and records actions in `logs/activity.log`.
    - Exports results as JSON reports in `outputs/reports/`.
    """)
    st.info("Select a module from the sidebar to begin. Sample data is available in data/sample_input.json.")

elif page == "CPU Scheduling":
    st.subheader("CPU Scheduling")
    st.write("Enter one process per row. Arrival time and burst time must be non-negative.")
    default = pd.DataFrame({"Process":["P1","P2","P3"], "Arrival":[0,1,2], "Burst":[5,3,1], "Priority":[2,1,3]})
    df = st.data_editor(default, num_rows="dynamic", use_container_width=True, key="cpu_editor")
    quantum = st.number_input("Round Robin time quantum", min_value=1, value=2)
    if st.button("Run CPU algorithms"):
        try:
            records = df.to_dict("records")
            results = run_scheduling(records, quantum)
            for algorithm, rows in results.items():
                st.markdown(f"**{algorithm}**")
                st.dataframe(pd.DataFrame(rows["processes"]), use_container_width=True)
                st.write(f"Average waiting time: **{rows['average_waiting_time']:.2f}** | "
                         f"Average turnaround time: **{rows['average_turnaround_time']:.2f}**")
            summary = [{"Algorithm":k, "Average waiting time":v["average_waiting_time"],
                        "Average turnaround time":v["average_turnaround_time"]} for k,v in results.items()]
            st.dataframe(pd.DataFrame(summary), use_container_width=True)
            save_json_report("cpu_scheduling", results)
            save_activity("CPU scheduling executed")
            st.success("Results saved to outputs/reports/.")
        except Exception as e:
            st.error(str(e))

elif page == "Memory Management":
    st.subheader("Memory Allocation")
    sizes = st.text_input("Memory block sizes (comma-separated)", "100, 500, 200, 300, 600")
    procs = st.text_input("Process sizes (comma-separated)", "212, 417, 112, 426")
    if st.button("Allocate memory"):
        try:
            blocks = [int(x.strip()) for x in sizes.split(",")]
            processes = [int(x.strip()) for x in procs.split(",")]
            result = allocate_memory(blocks, processes)
            st.dataframe(pd.DataFrame(result), use_container_width=True)
            save_json_report("memory_allocation", result)
            save_activity("Memory allocation executed")
        except Exception as e:
            st.error(str(e))

elif page == "Deadlock Avoidance":
    st.subheader("Banker's Algorithm")
    st.caption("Edit the example allocation and maximum matrices, or use the defaults.")
    allocation = [[0,1,0],[2,0,0],[3,0,2],[2,1,1],[0,0,2]]
    maximum = [[7,5,3],[3,2,2],[9,0,2],[2,2,2],[4,3,3]]
    available = [3,3,2]
    st.write("Available resources:", available)
    st.write("Allocation:", allocation)
    st.write("Maximum:", maximum)
    if st.button("Check safe state"):
        try:
            result = bankers_algorithm(allocation, maximum, available)
            st.json(result)
            save_json_report("bankers_algorithm", result)
            save_activity("Banker's algorithm executed")
        except Exception as e:
            st.error(str(e))

elif page == "Disk Scheduling":
    st.subheader("Disk Scheduling")
    requests = st.text_input("Disk request queue", "98, 183, 37, 122, 14, 124, 65, 67")
    head = st.number_input("Initial head position", min_value=0, value=53)
    disk_size = st.number_input("Disk size (tracks)", min_value=2, value=200)
    direction = st.selectbox("SCAN direction", ["right", "left"])
    if st.button("Run disk algorithms"):
        try:
            queue = [int(x.strip()) for x in requests.split(",")]
            result = run_disk_scheduling(queue, int(head), int(disk_size), direction)
            st.dataframe(pd.DataFrame([{"Algorithm":k, "Seek sequence":" → ".join(map(str,v["sequence"])),
                                        "Total head movement":v["total_movement"]} for k,v in result.items()]),
                         use_container_width=True)
            save_json_report("disk_scheduling", result)
            save_activity("Disk scheduling executed")
        except Exception as e:
            st.error(str(e))

elif page == "Reports":
    st.subheader("Reports and activity")
    report_dir = Path("outputs/reports")
    report_dir.mkdir(parents=True, exist_ok=True)
    reports = sorted(report_dir.glob("*.json"), key=lambda p:p.stat().st_mtime, reverse=True)
    if reports:
        for p in reports:
            st.download_button(f"Download {p.name}", p.read_bytes(), file_name=p.name, mime="application/json")
    else:
        st.info("No reports yet. Run a module to generate one.")
    log = Path("logs/activity.log")
    if log.exists():
        st.text_area("Activity log", log.read_text(encoding="utf-8"), height=250)
