#!/usr/bin/env python3
"""CLI for hospital + pharmacy demo ETL jobs (synthetic fixtures only)."""

from __future__ import annotations

import argparse
from pathlib import Path

from sg_demo_etl.pipeline import run_discharge_to_queue_etl, run_stock_normalize_etl


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Hospital + pharmacy data ETL demos (synthetic fixtures only).",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_discharge = sub.add_parser(
        "discharge-to-queue",
        help="Hospital discharge bundle → pharmacy dispense queue JSON",
    )
    p_discharge.add_argument(
        "--input",
        type=Path,
        required=True,
        help="Path to discharge_meds_bundle.json",
    )
    p_discharge.add_argument(
        "--output",
        type=Path,
        required=True,
        help="Path to write pharmacy_dispense_queue.json",
    )

    p_stock = sub.add_parser(
        "stock-normalize",
        help="Pharmacy inventory snapshot → normalized stock JSON",
    )
    p_stock.add_argument(
        "--input",
        type=Path,
        required=True,
        help="Path to pharmacy_stock_levels.json",
    )
    p_stock.add_argument(
        "--output",
        type=Path,
        required=True,
        help="Path to write pharmacy_stock_normalized.json",
    )

    args = parser.parse_args()
    if args.command == "discharge-to-queue":
        n = run_discharge_to_queue_etl(args.input, args.output)
        print(f"ETL OK: wrote {n} pharmacy queue line(s) to {args.output}")
    elif args.command == "stock-normalize":
        n = run_stock_normalize_etl(args.input, args.output)
        print(f"ETL OK: wrote {n} normalized stock row(s) to {args.output}")
    else:
        raise SystemExit(f"Unknown command: {args.command}")


if __name__ == "__main__":
    main()
