# CPU Scheduling Algorithm Simulator

An interactive, glassmorphic web-based **CPU Scheduling Algorithm Simulator** built for our **Operating Systems Final Lab Project**. It lets you simulate, visualize, and compare classic CPU scheduling algorithms in real time with Light and Dark mode support.

**Live Demo:** https://shaddhow.github.io/CPU-Scheduling-Simulator/

## Supported Algorithms

1. **FCFS** — First Come, First Served (Non-Preemptive)
2. **SJF** — Shortest Job First (Non-Preemptive)
3. **SRTF** — Shortest Remaining Time First (Preemptive)
4. **Priority** — Priority Scheduling (Non-Preemptive, lower number = higher priority)
5. **Priority (P)** — Preemptive Priority Scheduling
6. **Round Robin** — Configurable Time Quantum (`q`)

## Features

- **Interactive Gantt Chart:** Visual timeline with color-coded process blocks, idle gap detection, and custom hover tooltips (Start, Finish, Duration).
- **Execution Order:** Clear step-by-step execution sequence (`P1 → P2 → IDLE → ...`).
- **Real-Time Metrics:** Average Waiting Time, Average Turnaround Time, Average Response Time, and CPU Utilization (`%`).
- **Process Editor & Quick Presets:** Add/remove/edit processes directly, randomize workloads, or load built-in demos (**Balanced**, **Convoy Effect**, **Idle Gap**).
- **Results Table:** Complete per-process breakdown (`Arrival`, `Burst`, `Priority`, `Finish`, `Turnaround`, `Waiting`, `Response`) with averages.
- **Algorithm Comparison:** Side-by-side comparison across all 6 algorithms by **Waiting Time** or **Turnaround Time**, highlighting the lowest (best) result.
- **Light & Dark Theme:** Automatic system theme detection with manual toggle.

## How to Run

No installation or build step is required.

- **Direct:** Open `index.html` in any modern web browser.
- **Local Server:**
  ```bash
  python -m http.server 8000
  ```
  Then open `http://localhost:8000`.

## Contributors

- **Rahik Sultana** (`@rahik-sultana`)
- **Mahabub Shaddha**
