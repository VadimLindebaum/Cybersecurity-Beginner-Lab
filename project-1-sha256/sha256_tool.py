#!/usr/bin/env python3
"""Arvuta failide SHA-256 kontrollsummasid või võrdle kahte faili."""

import argparse
import hashlib
from pathlib import Path


def calculate_sha256(file_path: Path) -> str:
    """Tagastab faili SHA-256 kontrollsumma, lugedes faili plokkidena."""
    digest = hashlib.sha256()

    with file_path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)

    return digest.hexdigest()


def main() -> None:
    """Loeb käsurea argumendid ja käivitab valitud toimingu."""
    parser = argparse.ArgumentParser(
        description="SHA-256 failikontrolli õppevahend."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    hash_parser = subparsers.add_parser("hash", help="Arvuta faili kontrollsumma.")
    hash_parser.add_argument("file", type=Path, help="Kontrollitava faili asukoht.")

    compare_parser = subparsers.add_parser(
        "compare", help="Võrdle kahe faili kontrollsummasid."
    )
    compare_parser.add_argument("file1", type=Path)
    compare_parser.add_argument("file2", type=Path)

    args = parser.parse_args()

    try:
        if args.command == "hash":
            if not args.file.is_file():
                parser.error(f"Faili ei leitud: {args.file}")
            print(f"SHA-256  {args.file}: {calculate_sha256(args.file)}")
        elif args.command == "compare":
            for path in (args.file1, args.file2):
                if not path.is_file():
                    parser.error(f"Faili ei leitud: {path}")

            hash1 = calculate_sha256(args.file1)
            hash2 = calculate_sha256(args.file2)

            print(f"{args.file1}: {hash1}")
            print(f"{args.file2}: {hash2}")
            if hash1 == hash2:
                print("TULEMUS: kontrollsummad kattuvad; failide sisu on sama.")
            else:
                print("TULEMUS: kontrollsummad erinevad; failide sisu erineb.")
    except OSError as error:
        parser.error(f"Faili lugemine ebaõnnestus: {error}")


if __name__ == "__main__":
    main()
