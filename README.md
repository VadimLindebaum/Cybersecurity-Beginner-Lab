# Cybersecurity Beginner Lab

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Wireshark](https://img.shields.io/badge/Network_Analysis-Wireshark-1679A7?logo=wireshark&logoColor=white)
![Linux](https://img.shields.io/badge/Platform-Linux-FCC624?logo=linux&logoColor=black)
![Status](https://img.shields.io/badge/Level-Beginner-brightgreen)

A hands-on learning portfolio with three small cybersecurity projects. The lab focuses on file integrity, network traffic inspection, and Linux authentication-log analysis using beginner-friendly tools and documented workflows.

> **Purpose:** demonstrate foundational cybersecurity skills through practical, repeatable exercises. This is a learning project, not a production security product.

## Projects

### 1. SHA-256 File Integrity Checker
**Technology:** Python, `hashlib`, command-line interface

- Calculate a file's SHA-256 checksum.
- Compare checksums to check whether two files have identical content.
- Practise file handling and cryptographic hashing fundamentals.

**Run:**
```bash
python project-1-sha256/sha256_tool.py hash README.md
python project-1-sha256/sha256_tool.py compare README.md README.md
```

[Open Project 1](project-1-sha256/)

### 2. Wireshark Network Traffic Analysis
**Technology:** Wireshark, TCP/IP, DNS, display filters, PCAPNG

- Capture traffic from a device or lab network you are authorised to inspect.
- Explore common protocols and packet details.
- Use practical display filters provided in `filters.txt`.

**Getting started:** open Wireshark, select your own active network interface, capture a short session, and apply the filters in [project-2-wireshark/filters.txt](project-2-wireshark/filters.txt).

[Open Project 2](project-2-wireshark/)

### 3. Linux Authentication Log Analyzer
**Technology:** Python, Linux, log analysis

- Read authentication log entries.
- Identify failed login attempts in the supplied sample log.
- Practise recognising repeated authentication failures and documenting findings.

**Run:**
```bash
python project-3-linux-logs/log_analyzer.py project-3-linux-logs/sample_auth.log
```

Typical authentication log locations include `/var/log/auth.log` on Debian/Ubuntu and `/var/log/secure` on some other distributions. Access may require appropriate permissions.

[Open Project 3](project-3-linux-logs/)

## Skills demonstrated

- **Python fundamentals:** scripts, file handling, command-line arguments and standard-library modules.
- **Cybersecurity foundations:** SHA-256 hashing, file integrity and authentication-event review.
- **Networking:** packet inspection, TCP/IP concepts, DNS and Wireshark display filters.
- **Linux:** working with authentication logs and command-line tools.
- **Documentation:** recording procedures, observations and findings in structured reports.

## Repository structure

```text
Cybersecurity-Beginner-Lab/
├── README.md
├── project-1-sha256/
│   ├── sha256_tool.py
│   └── README.md
├── project-2-wireshark/
│   ├── README.md
│   └── filters.txt
├── project-3-linux-logs/
│   ├── log_analyzer.py
│   ├── sample_auth.log
│   └── README.md
└── reports/
    └── report-template.md
```

## Requirements

- Python 3.9 or newer (the Python projects use the standard library).
- Wireshark for the network-analysis exercise.
- Linux or a Linux virtual machine for working with system authentication logs.

No third-party Python packages are required for the supplied scripts.

## Learning workflow

1. Read the README in each project folder.
2. Run the exercise using the supplied sample data or your own authorised lab data.
3. Record what you did, what you observed, and what the results mean.
4. Use [reports/report-template.md](reports/report-template.md) to document each exercise.

## Safety and responsible use

- Analyse only your own devices, files and networks, or systems for which you have explicit permission.
- Do not capture or inspect other people's traffic without authorisation.
- Treat PCAP files and authentication logs as potentially sensitive; do not publish them if they contain personal or confidential information.
- Use this repository for education and defensive learning.

## Future improvements

- Add automated tests for the Python scripts.
- Include anonymised example screenshots and sample analysis reports.
- Expand log analysis with configurable event summaries.
- Add a small glossary of networking and security concepts.

---

**Author:** [Vadim Lindebaum](https://github.com/VadimLindebaum)  
**Repository:** [Cybersecurity-Beginner-Lab](https://github.com/VadimLindebaum/Cybersecurity-Beginner-Lab)
