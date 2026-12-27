# System Telemetry & Performance Dashboard

A Windows-first system telemetry and performance analysis tool that collects real computer metrics, stores historical measurements, detects unusual behaviour, and presents actionable insights through a local dashboard.

> **Project status:** Initial repository scaffold. Core monitoring and dashboard features are planned and will be implemented in three development phases. Features are not considered complete until implemented and tested.

## Why this project?

When a computer becomes slow, it is not always obvious why. CPU load, memory pressure, disk activity, network traffic, and individual processes can all contribute.

This project aims to make those signals easier to understand through a complete engineering pipeline:

**Collect → Store → Analyze → Visualize**

The focus is on real telemetry and evidence-based performance investigation, not simulated dashboard values.

## Planned capabilities

### Phase 1 — Monitoring engine
- Collect aggregate and per-core CPU utilization.
- Track total, used, and available memory.
- Measure disk read/write and network throughput.
- Collect battery level and charging state when supported.
- Inspect per-process CPU and memory usage.
- Store timestamped measurements in SQLite.
- Run a configurable local background collector.

### Phase 2 — Performance intelligence
- Calculate rolling statistics and configurable thresholds.
- Detect unusual CPU, memory, disk, network, and battery behaviour.
- Record anomaly severity and supporting measurements.
- Compare historical time windows.
- Generate CSV, JSON, and HTML performance reports.

### Phase 3 — Dashboard and release
- Build a responsive local dashboard with dark/light themes.
- Visualize live and historical metrics.
- Add a read-only process explorer.
- Provide an anomaly center and historical analysis.
- Integrate the collector, API, storage, and frontend.
- Document setup, testing, and deployment limitations.

## Architecture

The local collector is responsible for reading metrics from the computer being monitored. The API and dashboard consume measurements from that local collection pipeline.

```text
┌──────────────────────────────┐
│       Windows Computer       │
│                              │
│  psutil-based Local Collector│
│       │                      │
│       ▼                      │
│  Metrics & Process Sampling  │
└──────────────┬───────────────┘
               │
               ▼
       ┌──────────────┐
       │   SQLite     │
       │ Time-series  │
       │  measurements│
       └──────┬───────┘
              │
              ▼
       ┌──────────────┐
       │ Analysis/API │
       │ FastAPI      │
       └──────┬───────┘
              │
              ▼
       ┌──────────────┐
       │ Web Dashboard│
       │ HTML/CSS/JS  │
       └──────────────┘
```

**Local-first design:** A hosted server cannot directly inspect your laptop's CPU, memory, disks, or battery. Real device monitoring therefore requires a collector running on the device. A remotely hosted dashboard, if added later, must connect to an explicitly configured agent; it must never imply that a cloud server is monitoring the visitor's own computer.

## Technology stack

| Area | Technology |
|---|---|
| Language | Python |
| System metrics | psutil |
| API | FastAPI |
| Storage | SQLite |
| Data analysis | pandas, NumPy |
| Dashboard | HTML, CSS, JavaScript, Chart.js |
| Testing | pytest |
| CI | GitHub Actions |

The stack may be adjusted when implementation or compatibility testing justifies a change.

## Repository layout

The intended modular layout is:

```text
system-telemetry-dashboard/
├── collector/       # Local metric and process collection
├── storage/         # SQLite persistence and queries
├── analysis/        # Statistics, anomalies, and correlation
├── backend/         # FastAPI routes and services
├── dashboard/       # Browser interface, styles, and scripts
├── reports/         # CSV, JSON, and HTML exports
├── config/          # Application settings
├── tests/           # Automated tests
├── .github/
│   └── workflows/   # Continuous integration
├── requirements.txt
├── README.md
└── .gitignore
```

## Development status

| Phase | Scope | Status |
|---|---|---|
| 1 | Local monitoring engine and SQLite storage | Planned |
| 2 | Anomaly detection, process insights, and reports | Planned |
| 3 | Dashboard integration, documentation, and release | Planned |

## Platform notes

- The initial target is Windows 10 and Windows 11.
- Battery metrics are optional because desktop computers may not have a battery.
- Some process or hardware metrics may be unavailable without elevated permissions.
- The application is intended to monitor read-only system information; it will not terminate processes or modify system settings.
- Sampling frequency and retention must be configurable to limit resource and storage usage.

## Setup

The initial repository scaffold is being prepared. Installation and run commands will be added once the Phase 1 application entry points are implemented and verified.

The planned environment is Python 3.11 or newer.

## Testing

Automated tests will use pytest. Tests for system metrics should isolate operating-system calls so they can run reliably in CI; separate integration checks will validate collection on a real Windows machine.

## Security and privacy

- Keep monitoring local by default.
- Do not upload telemetry to third parties.
- Do not collect file contents, keystrokes, or personal documents.
- Validate API inputs and restrict local monitoring controls to the local application.
- Do not expose secrets, machine identifiers, or sensitive process details in reports by default.

## License

This project is intended to be released under the MIT License. A license file will be added before the first public release.
