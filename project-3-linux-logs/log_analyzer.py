#!/usr/bin/env python3
"""Otsib Linuxi autentimislogist lihtsaid huvipakkuvaid sündmusi."""

import argparse
import re
from collections import Counter
from pathlib import Path


FAILED_PATTERNS = [
    re.compile(r"Failed password for (?:invalid user )?(?P<user>\S+) from (?P<ip>\S+)", re.I),
    re.compile(r"authentication failure.*rhost=(?P<ip>\S+).*user=(?P<user>\S+)", re.I),
]


def analyze_log(file_path: Path) -> tuple[int, Counter, list[str]]:
    """Loendab ebaõnnestunud sisselogimised kasutaja ja IP-aadressi järgi."""
    total = 0
    by_ip = Counter()
    by_user = Counter()
    matched_lines = []

    with file_path.open("r", encoding="utf-8", errors="replace") as log_file:
        for line in log_file:
            for pattern in FAILED_PATTERNS:
                match = pattern.search(line)
                if match:
                    total += 1
                    groups = match.groupdict()
                    ip = groups.get("ip", "teadmata")
                    user = groups.get("user", "teadmata")
                    by_ip[ip] += 1
                    by_user[user] += 1
                    matched_lines.append(line.rstrip())
                    break

    return total, by_ip, matched_lines


def main() -> None:
    """Käivitab logianalüüsi ja kuvab kokkuvõtte."""
    parser = argparse.ArgumentParser(
        description="Lihtne Linuxi autentimislogi analüsaator."
    )
    parser.add_argument("logfile", type=Path, help="Logifaili asukoht.")
    parser.add_argument(
        "--threshold",
        type=int,
        default=3,
        help="Mitu ebaõnnestunud katset ühelt IP-lt märgistada (vaikimisi 3).",
    )
    args = parser.parse_args()

    if args.threshold < 1:
        parser.error("--threshold peab olema vähemalt 1.")
    if not args.logfile.is_file():
        parser.error(f"Logifaili ei leitud: {args.logfile}")

    try:
        total, by_ip, lines = analyze_log(args.logfile)
    except OSError as error:
        parser.error(f"Logifaili lugemine ebaõnnestus: {error}")

    print(f"Analüüsitud fail: {args.logfile}")
    print(f"Tuvastatud ebaõnnestunud autentimiskatseid: {total}")

    if not by_ip:
        print("Sobivaid sündmusi ei leitud.")
        return

    print("\\nSündmused IP-aadressi järgi:")
    for ip, count in by_ip.most_common():
        marker = "  <-- vajab ülevaatust" if count >= args.threshold else ""
        print(f"{ip}: {count}{marker}")

    print("\\nVastavad logiread:")
    for line in lines:
        print(line)

    print("\\nMärkus: korduvad ebaõnnestunud katsed on uurimist väärt, "
          "kuid ei tõesta iseenesest rünnakut.")


if __name__ == "__main__":
    main()
