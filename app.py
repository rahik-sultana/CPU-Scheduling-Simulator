import streamlit as st
import pandas as pd
import plotly.express as px

# --- Page Config ---
st.set_page_config(page_title="CPU Scheduling Simulator", page_icon="⚙️", layout="wide")

# --- Sidebar Theme Toggle ---
st.sidebar.header("🎨 Appearance")
dark_mode = st.sidebar.toggle("🌙 Dark Mode", value=True)

# --- Dynamic Glassmorphism CSS (Light & Dark Mode) ---
if dark_mode:
    st.markdown("""
    <style>
        @keyframes gradientFlow {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        /* Rich Layered Dark Glassy Background */
        .stApp {
            background-color: #090d16;
            background-image:
                radial-gradient(at 15% 20%, rgba(99, 102, 241, 0.28) 0px, transparent 50%),
                radial-gradient(at 85% 25%, rgba(14, 165, 233, 0.24) 0px, transparent 50%),
                radial-gradient(at 50% 85%, rgba(168, 85, 247, 0.24) 0px, transparent 55%),
                linear-gradient(-45deg, #090d16, #11192c, #1a1438, #0c223b);
            background-size: 200% 200%;
            animation: gradientFlow 14s ease infinite;
            background-attachment: fixed;
            color: #f1f5f9;
        }

        h1, h2, h3, h4, p, label, .stMarkdown, [data-testid="stMetricLabel"], [data-testid="stMetricValue"] {
            color: #f8fafc !important;
        }

        /* Frosted Dark Glass Sidebar */
        [data-testid="stSidebar"] {
            background: rgba(15, 23, 42, 0.55) !important;
            backdrop-filter: blur(18px) !important;
            -webkit-backdrop-filter: blur(18px) !important;
            border-right: 1px solid rgba(255, 255, 255, 0.14);
        }

        /* Glassy Radio Algorithm Selector (Dark Mode) */
        div[role="radiogroup"] > label {
            background: rgba(30, 41, 59, 0.45) !important;
            backdrop-filter: blur(12px) !important;
            border: 1px solid rgba(255, 255, 255, 0.14) !important;
            border-radius: 12px !important;
            padding: 8px 14px !important;
            margin-bottom: 6px !important;
            width: 100% !important;
            transition: all 0.2s ease;
        }
        div[role="radiogroup"] > label:hover {
            background: rgba(99, 102, 241, 0.35) !important;
            border-color: rgba(129, 140, 248, 0.5) !important;
        }

        /* Glassy KPI Metric Cards */
        [data-testid="stMetric"] {
            background: rgba(30, 41, 59, 0.45);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border-radius: 18px;
            padding: 18px 22px;
            border: 1px solid rgba(255, 255, 255, 0.16);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.35);
        }

        /* Glassy Containers & Charts */
        [data-testid="stPlotlyChart"], .glass-box {
            background: rgba(22, 32, 51, 0.45);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border-radius: 18px;
            padding: 14px;
            border: 1px solid rgba(255, 255, 255, 0.16);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.30);
        }

        /* Pure Glassy Result Table (Dark Mode) */
        .glass-table {
            width: 100%;
            border-collapse: separate;
            border-spacing: 0;
            background: rgba(15, 23, 42, 0.35);
            backdrop-filter: blur(18px);
            -webkit-backdrop-filter: blur(18px);
            border-radius: 18px;
            overflow: hidden;
            border: 1px solid rgba(255, 255, 255, 0.16);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
            color: #f8fafc;
            margin-bottom: 16px;
        }
        .glass-table th {
            background: rgba(99, 102, 241, 0.22);
            padding: 13px 16px;
            text-align: center;
            font-weight: 700;
            color: #e0e7ff;
            border-bottom: 1px solid rgba(255, 255, 255, 0.15);
        }
        .glass-table td {
            padding: 11px 16px;
            text-align: center;
            border-bottom: 1px solid rgba(255, 255, 255, 0.08);
            color: #f1f5f9;
        }
        .glass-table tr:hover td {
            background: rgba(255, 255, 255, 0.07);
        }
        .glass-table tr:last-child td {
            border-bottom: none;
        }

        .exec-order {
            background: rgba(30, 41, 59, 0.65);
            backdrop-filter: blur(14px);
            border-radius: 50px;
            padding: 10px 22px;
            border: 1px solid rgba(148, 163, 184, 0.3);
            font-weight: 600;
            color: #e2e8f0;
            display: inline-block;
            margin-bottom: 12px;
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.25);
        }

        /* Sidebar & Main Buttons in Dark Mode */
        button[kind="secondary"] {
            background: rgba(30, 41, 59, 0.55) !important;
            backdrop-filter: blur(12px) !important;
            color: #f8fafc !important;
            border: 1px solid rgba(255, 255, 255, 0.18) !important;
            border-radius: 12px !important;
            transition: all 0.2s ease;
        }
        button[kind="secondary"]:hover {
            background: rgba(99, 102, 241, 0.45) !important;
            border-color: rgba(129, 140, 248, 0.6) !important;
        }

        /* Tabs Text Color */
        button[data-baseweb="tab"] p {
            color: #cbd5e1 !important;
        }
        button[data-baseweb="tab"][aria-selected="true"] p {
            color: #818cf8 !important;
            font-weight: 700 !important;
        }

        header[data-testid="stHeader"] {
            background: transparent !important;
        }

        /* Glassy Input Boxes (Dark Mode) */
        div[data-testid="stTextInput"] > div > div,
        div[data-testid="stNumberInput"] > div > div {
            background: rgba(15, 23, 42, 0.40) !important;
            backdrop-filter: blur(14px) !important;
            border: 1px solid rgba(255, 255, 255, 0.16) !important;
            border-radius: 12px !important;
        }
        div[data-testid="stTextInput"] input,
        div[data-testid="stNumberInput"] input {
            background: transparent !important;
            color: #f8fafc !important;
            text-align: center !important;
        }
        div[data-testid="stNumberInput"] button {
            background: rgba(30, 41, 59, 0.55) !important;
            color: #f8fafc !important;
            border: none !important;
        }
    </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <style>
        @keyframes gradientFlow {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        .stApp {
            background: linear-gradient(-45deg, #e0eafc, #d4e4ff, #e8dff5, #d0f0fd, #e2ebf0);
            background-size: 400% 400%;
            animation: gradientFlow 14s ease infinite;
            background-attachment: fixed;
            color: #0f172a;
        }

        [data-testid="stSidebar"] {
            background: rgba(255, 255, 255, 0.45) !important;
            backdrop-filter: blur(14px) !important;
            -webkit-backdrop-filter: blur(14px) !important;
            border-right: 1px solid rgba(255, 255, 255, 0.6);
        }

        /* Glassy Radio Algorithm Selector (Light Mode) */
        div[role="radiogroup"] > label {
            background: rgba(255, 255, 255, 0.45) !important;
            backdrop-filter: blur(12px) !important;
            border: 1px solid rgba(255, 255, 255, 0.8) !important;
            border-radius: 12px !important;
            padding: 8px 14px !important;
            margin-bottom: 6px !important;
            width: 100% !important;
            transition: all 0.2s ease;
        }
        div[role="radiogroup"] > label:hover {
            background: rgba(99, 102, 241, 0.18) !important;
            border-color: rgba(99, 102, 241, 0.4) !important;
        }

        [data-testid="stMetric"] {
            background: rgba(255, 255, 255, 0.55);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border-radius: 18px;
            padding: 18px 22px;
            border: 1px solid rgba(255, 255, 255, 0.75);
            box-shadow: 0 8px 24px rgba(31, 38, 135, 0.08);
        }

        [data-testid="stPlotlyChart"], .glass-box {
            background: rgba(255, 255, 255, 0.45);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border-radius: 18px;
            padding: 14px;
            border: 1px solid rgba(255, 255, 255, 0.75);
            box-shadow: 0 8px 24px rgba(31, 38, 135, 0.06);
        }

        /* Pure Glassy Result Table (Light Mode) */
        .glass-table {
            width: 100%;
            border-collapse: separate;
            border-spacing: 0;
            background: rgba(255, 255, 255, 0.40);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border-radius: 18px;
            overflow: hidden;
            border: 1px solid rgba(255, 255, 255, 0.8);
            box-shadow: 0 8px 24px rgba(31, 38, 135, 0.08);
            color: #0f172a;
            margin-bottom: 16px;
        }
        .glass-table th {
            background: rgba(99, 102, 241, 0.14);
            padding: 13px 16px;
            text-align: center;
            font-weight: 700;
            color: #1e1b4b;
            border-bottom: 1px solid rgba(255, 255, 255, 0.6);
        }
        .glass-table td {
            padding: 11px 16px;
            text-align: center;
            border-bottom: 1px solid rgba(15, 23, 42, 0.06);
        }
        .glass-table tr:hover td {
            background: rgba(255, 255, 255, 0.35);
        }
        .glass-table tr:last-child td {
            border-bottom: none;
        }

        .exec-order {
            background: rgba(255, 255, 255, 0.65);
            backdrop-filter: blur(10px);
            border-radius: 50px;
            padding: 10px 22px;
            border: 1px solid rgba(255, 255, 255, 0.85);
            font-weight: 600;
            color: #1e293b;
            display: inline-block;
            margin-bottom: 12px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
        }

        button[kind="secondary"] {
            background: rgba(255, 255, 255, 0.50) !important;
            backdrop-filter: blur(10px) !important;
            border: 1px solid rgba(255, 255, 255, 0.85) !important;
            border-radius: 12px !important;
        }

        header[data-testid="stHeader"] {
            background: transparent !important;
        }

        /* Glassy Input Boxes (Light Mode) */
        div[data-testid="stTextInput"] > div > div,
        div[data-testid="stNumberInput"] > div > div {
            background: rgba(255, 255, 255, 0.45) !important;
            backdrop-filter: blur(12px) !important;
            border: 1px solid rgba(255, 255, 255, 0.85) !important;
            border-radius: 12px !important;
        }
        div[data-testid="stTextInput"] input,
        div[data-testid="stNumberInput"] input {
            background: transparent !important;
            color: #0f172a !important;
            text-align: center !important;
        }
    </style>
    """, unsafe_allow_html=True)

st.title("⚙️ CPU Scheduling Algorithm Simulator")
st.markdown("Simulate and compare **FCFS, SJF, SRTF, Priority, and Round Robin** with interactive Gantt Charts.")

# --- Session State for Presets ---
if "process_data" not in st.session_state:
    st.session_state.process_data = pd.DataFrame({
        "Process": ["P1", "P2", "P3", "P4"],
        "Arrival Time": [0, 1, 2, 3],
        "Burst Time": [6, 4, 2, 3],
        "Priority": [2, 1, 4, 3]
    })

# --- Sidebar Controls ---
st.sidebar.markdown("---")
st.sidebar.header("🛠️ Simulation Settings")
algorithm = st.sidebar.radio(
    "Select Scheduling Algorithm",
    [
        "FCFS",
        "SJF (Non-Preemptive)",
        "SRTF (Preemptive)",
        "Priority (Non-Preemptive)",
        "Priority (Preemptive)",
        "Round Robin"
    ]
)

time_quantum = 2
if algorithm == "Round Robin":
    time_quantum = st.sidebar.slider("Time Quantum (q)", min_value=1, max_value=10, value=2)

st.sidebar.markdown("---")
st.sidebar.subheader("⚡ Quick Test Presets")

if st.sidebar.button("📌 Default Balanced Set", width="stretch"):
    st.session_state.process_data = pd.DataFrame({
        "Process": ["P1", "P2", "P3", "P4"],
        "Arrival Time": [0, 1, 2, 3],
        "Burst Time": [6, 4, 2, 3],
        "Priority": [2, 1, 4, 3]
    })
    st.rerun()

if st.sidebar.button("🐢 Convoy Effect Demo", width="stretch"):
    st.session_state.process_data = pd.DataFrame({
        "Process": ["P1", "P2", "P3", "P4"],
        "Arrival Time": [0, 1, 2, 3],
        "Burst Time": [12, 2, 1, 2],
        "Priority": [3, 1, 2, 4]
    })
    st.rerun()

if st.sidebar.button("⏸️ CPU Idle Gap Demo", width="stretch"):
    st.session_state.process_data = pd.DataFrame({
        "Process": ["P1", "P2", "P3"],
        "Arrival Time": [2, 5, 10],
        "Burst Time": [2, 3, 4],
        "Priority": [2, 1, 3]
    })
    st.rerun()

st.sidebar.markdown("---")
tip_bg = "rgba(56, 189, 248, 0.16)" if dark_mode else "rgba(255, 255, 255, 0.65)"
tip_border = "rgba(56, 189, 248, 0.35)" if dark_mode else "rgba(255, 255, 255, 0.85)"
tip_text = "#e0f2fe" if dark_mode else "#1e293b"

st.sidebar.markdown(f"""
<div style="background:{tip_bg}; backdrop-filter:blur(12px); border:1px solid {tip_border};
border-radius:14px; padding:14px 16px; color:{tip_text}; font-size:14px; line-height:1.5;
box-shadow: 0 4px 16px rgba(0, 0, 0, 0.15);">
    💡 <b>Tip:</b> Priority 1 = Highest Priority. Edit values directly in the table!
</div>
""", unsafe_allow_html=True)

# --- Glassy Process Input Table ---
st.subheader("1️⃣ Process Input Table")

header_bg = "rgba(99, 102, 241, 0.22)" if dark_mode else "rgba(99, 102, 241, 0.14)"
border_col = "rgba(255, 255, 255, 0.16)" if dark_mode else "rgba(255, 255, 255, 0.8)"
header_txt = "#e0e7ff" if dark_mode else "#1e1b4b"

st.markdown(f"""
<div style="background:{header_bg}; backdrop-filter:blur(16px); border:1px solid {border_col};
border-radius:14px; padding:12px 16px; margin-bottom:10px; font-weight:700; color:{header_txt}; display:flex; text-align:center;">
    <div style="flex:1.2;">Process ID</div>
    <div style="flex:1.5;">Arrival Time (AT)</div>
    <div style="flex:1.5;">Burst Time (BT)</div>
    <div style="flex:1.5;">Priority</div>
    <div style="flex:0.6;">Action</div>
</div>
""", unsafe_allow_html=True)

updated_rows = []
df_current = st.session_state.process_data.reset_index(drop=True)

for idx, row in df_current.iterrows():
    c1, c2, c3, c4, c5 = st.columns([1.2, 1.5, 1.5, 1.5, 0.6])
    p_name = c1.text_input("Process", value=str(row["Process"]), key=f"p_{idx}", label_visibility="collapsed")
    at_val = c2.number_input("AT", min_value=0, value=int(row["Arrival Time"]), step=1, key=f"at_{idx}", label_visibility="collapsed")
    bt_val = c3.number_input("BT", min_value=1, value=int(row["Burst Time"]), step=1, key=f"bt_{idx}", label_visibility="collapsed")
    pr_val = c4.number_input("Priority", min_value=1, value=int(row["Priority"]), step=1, key=f"pr_{idx}", label_visibility="collapsed")

    if c5.button("🗑️", key=f"del_{idx}", help="Remove Process") and len(df_current) > 1:
        st.session_state.process_data = df_current.drop(idx).reset_index(drop=True)
        st.rerun()

    updated_rows.append({
        "Process": p_name,
        "Arrival Time": at_val,
        "Burst Time": bt_val,
        "Priority": pr_val
    })

st.session_state.process_data = pd.DataFrame(updated_rows)

if st.button("➕ Add New Process"):
    next_num = len(st.session_state.process_data) + 1
    new_row = pd.DataFrame({
        "Process": [f"P{next_num}"],
        "Arrival Time": [0],
        "Burst Time": [3],
        "Priority": [1]
    })
    st.session_state.process_data = pd.concat([st.session_state.process_data, new_row], ignore_index=True)
    st.rerun()

edited_df = st.session_state.process_data

# --- Scheduling Algorithms Logic ---
def run_scheduler(df, algo, tq=2):
    processes = df.dropna().to_dict("records")
    n = len(processes)
    for p in processes:
        p["Arrival Time"] = int(p["Arrival Time"])
        p["Burst Time"] = int(p["Burst Time"])
        p["Priority"] = int(p["Priority"])
        p["Remaining"] = p["Burst Time"]
        p["CT"] = 0
        p["TAT"] = 0
        p["WT"] = 0

    time = 0
    completed = 0
    gantt = []

    if algo == "FCFS":
        processes.sort(key=lambda x: (x["Arrival Time"], x["Process"]))
        for p in processes:
            if time < p["Arrival Time"]:
                gantt.append({"Process": "IDLE", "Start": time, "Finish": p["Arrival Time"]})
                time = p["Arrival Time"]
            start = time
            time += p["Burst Time"]
            p["CT"] = time
            gantt.append({"Process": p["Process"], "Start": start, "Finish": time})

    elif algo == "SJF (Non-Preemptive)":
        done = [False] * n
        while completed < n:
            idx = -1
            min_bt = float("inf")
            for i in range(n):
                if processes[i]["Arrival Time"] <= time and not done[i]:
                    if processes[i]["Burst Time"] < min_bt:
                        min_bt = processes[i]["Burst Time"]
                        idx = i
            if idx == -1:
                gantt.append({"Process": "IDLE", "Start": time, "Finish": time + 1})
                time += 1
            else:
                start = time
                time += processes[idx]["Burst Time"]
                processes[idx]["CT"] = time
                done[idx] = True
                completed += 1
                gantt.append({"Process": processes[idx]["Process"], "Start": start, "Finish": time})

    elif algo == "SRTF (Preemptive)":
        while completed < n:
            idx = -1
            min_rem = float("inf")
            for i in range(n):
                if processes[i]["Arrival Time"] <= time and processes[i]["Remaining"] > 0:
                    if processes[i]["Remaining"] < min_rem:
                        min_rem = processes[i]["Remaining"]
                        idx = i
            if idx == -1:
                gantt.append({"Process": "IDLE", "Start": time, "Finish": time + 1})
                time += 1
            else:
                gantt.append({"Process": processes[idx]["Process"], "Start": time, "Finish": time + 1})
                processes[idx]["Remaining"] -= 1
                time += 1
                if processes[idx]["Remaining"] == 0:
                    processes[idx]["CT"] = time
                    completed += 1

    elif algo == "Priority (Non-Preemptive)":
        done = [False] * n
        while completed < n:
            idx = -1
            best_prio = float("inf")
            for i in range(n):
                if processes[i]["Arrival Time"] <= time and not done[i]:
                    if processes[i]["Priority"] < best_prio:
                        best_prio = processes[i]["Priority"]
                        idx = i
            if idx == -1:
                gantt.append({"Process": "IDLE", "Start": time, "Finish": time + 1})
                time += 1
            else:
                start = time
                time += processes[idx]["Burst Time"]
                processes[idx]["CT"] = time
                done[idx] = True
                completed += 1
                gantt.append({"Process": processes[idx]["Process"], "Start": start, "Finish": time})

    elif algo == "Priority (Preemptive)":
        while completed < n:
            idx = -1
            best_prio = float("inf")
            for i in range(n):
                if processes[i]["Arrival Time"] <= time and processes[i]["Remaining"] > 0:
                    if processes[i]["Priority"] < best_prio:
                        best_prio = processes[i]["Priority"]
                        idx = i
            if idx == -1:
                gantt.append({"Process": "IDLE", "Start": time, "Finish": time + 1})
                time += 1
            else:
                gantt.append({"Process": processes[idx]["Process"], "Start": time, "Finish": time + 1})
                processes[idx]["Remaining"] -= 1
                time += 1
                if processes[idx]["Remaining"] == 0:
                    processes[idx]["CT"] = time
                    completed += 1

    elif algo == "Round Robin":
        processes.sort(key=lambda x: x["Arrival Time"])
        queue = []
        visited = [False] * n

        while completed < n:
            for i in range(n):
                if processes[i]["Arrival Time"] <= time and not visited[i]:
                    queue.append(i)
                    visited[i] = True
            if not queue:
                gantt.append({"Process": "IDLE", "Start": time, "Finish": time + 1})
                time += 1
                continue

            idx = queue.pop(0)
            exec_time = min(tq, processes[idx]["Remaining"])
            start = time
            time += exec_time
            processes[idx]["Remaining"] -= exec_time
            gantt.append({"Process": processes[idx]["Process"], "Start": start, "Finish": time})

            for i in range(n):
                if processes[i]["Arrival Time"] <= time and not visited[i]:
                    queue.append(i)
                    visited[i] = True

            if processes[idx]["Remaining"] > 0:
                queue.append(idx)
            else:
                processes[idx]["CT"] = time
                completed += 1

    # Merge consecutive identical blocks
    merged_gantt = []
    for block in gantt:
        if merged_gantt and merged_gantt[-1]["Process"] == block["Process"]:
            merged_gantt[-1]["Finish"] = block["Finish"]
        else:
            merged_gantt.append(block)

    for p in processes:
        p["TAT"] = p["CT"] - p["Arrival Time"]
        p["WT"] = p["TAT"] - p["Burst Time"]

    res_df = pd.DataFrame(processes)[["Process", "Arrival Time", "Burst Time", "Priority", "CT", "TAT", "WT"]]
    res_df = res_df.sort_values("Process").reset_index(drop=True)
    return res_df, pd.DataFrame(merged_gantt)

# --- Chart Theme Helper ---
chart_text_color = "#f8fafc" if dark_mode else "#0f172a"
chart_plot_bg = "rgba(15, 23, 42, 0.45)" if dark_mode else "rgba(255, 255, 255, 0.35)"
chart_grid_color = "rgba(255, 255, 255, 0.12)" if dark_mode else "rgba(15, 23, 42, 0.08)"

custom_colors = {
    "P1": "#6366F1",   # Indigo
    "P2": "#0EA5E9",   # Sky Blue
    "P3": "#10B981",   # Emerald Green
    "P4": "#F59E0B",   # Amber
    "P5": "#A855F7",   # Purple
    "P6": "#EC4899",   # Pink
    "IDLE": "#64748B"  # Slate Grey
}

# --- Run & Display Results ---
if not edited_df.empty:
    tab1, tab2 = st.tabs(["📊 Single Algorithm Simulation", "⚖️ Compare All Algorithms"])

    with tab1:
        res_df, gantt_df = run_scheduler(edited_df, algorithm, time_quantum)

        avg_wt = res_df["WT"].mean()
        avg_tat = res_df["TAT"].mean()
        total_time = gantt_df["Finish"].max()
        idle_df = gantt_df[gantt_df["Process"] == "IDLE"]
        idle_time = (idle_df["Finish"] - idle_df["Start"]).sum() if not idle_df.empty else 0
        cpu_util = ((total_time - idle_time) / total_time) * 100 if total_time > 0 else 0

        col1, col2, col3 = st.columns(3)
        col1.metric("⏱️ Average Waiting Time", f"{avg_wt:.2f} ms")
        col2.metric("🔄 Average Turnaround Time", f"{avg_tat:.2f} ms")
        col3.metric("⚡ CPU Utilization", f"{cpu_util:.1f}%")

        st.subheader(f"📈 Gantt Chart ({algorithm})")

        exec_sequence = " → ".join(gantt_df["Process"].tolist())
        st.markdown(f'<div class="exec-order">🧭 Execution Order: {exec_sequence}</div>', unsafe_allow_html=True)

        gantt_df["Duration"] = gantt_df["Finish"] - gantt_df["Start"]
        fig = px.bar(
            gantt_df,
            x="Duration",
            y=["CPU Timeline"] * len(gantt_df),
            base="Start",
            color="Process",
            color_discrete_map=custom_colors,
            color_discrete_sequence=px.colors.qualitative.Pastel,
            orientation="h",
            text="Process",
            hover_data=["Start", "Finish", "Duration"],
            height=220
        )
        fig.update_traces(
            textposition="inside",
            insidetextanchor="middle",
            textfont=dict(size=15, color="white", family="Arial Black"),
            marker_line_color="rgba(255, 255, 255, 0.5)",
            marker_line_width=2
        )
        fig.update_layout(
            xaxis_title="Time (units)",
            yaxis_title="",
            font=dict(color=chart_text_color),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor=chart_plot_bg,
            xaxis=dict(gridcolor=chart_grid_color),
            margin=dict(l=10, r=10, t=20, b=20)
        )
        st.plotly_chart(fig, width="stretch")

        st.subheader("📋 Process Execution Metrics")
        st.markdown(res_df.to_html(index=False, classes="glass-table"), unsafe_allow_html=True)

    with tab2:
        st.subheader("🏆 Performance Comparison Across All Algorithms")
        algos = [
            "FCFS",
            "SJF (Non-Preemptive)",
            "SRTF (Preemptive)",
            "Priority (Non-Preemptive)",
            "Priority (Preemptive)",
            "Round Robin"
        ]
        comp_list = []
        for a in algos:
            r_df, _ = run_scheduler(edited_df, a, time_quantum)
            comp_list.append({
                "Algorithm": a,
                "Avg Waiting Time": round(r_df["WT"].mean(), 2),
                "Avg Turnaround Time": round(r_df["TAT"].mean(), 2)
            })
        comp_df = pd.DataFrame(comp_list)

        c1, c2 = st.columns([1, 1.3])
        with c1:
            st.markdown(comp_df.to_html(index=False, classes="glass-table"), unsafe_allow_html=True)
        with c2:
            fig_comp = px.bar(
                comp_df.melt(id_vars="Algorithm", var_name="Metric", value_name="Time"),
                x="Algorithm",
                y="Time",
                color="Metric",
                color_discrete_sequence=["#6366F1", "#10B981"],
                barmode="group",
                title="Average Waiting vs Turnaround Time"
            )
            fig_comp.update_layout(
                font=dict(color=chart_text_color),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor=chart_plot_bg,
                xaxis=dict(gridcolor=chart_grid_color),
                yaxis=dict(gridcolor=chart_grid_color)
            )
            st.plotly_chart(fig_comp, width="stretch")