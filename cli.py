import argparse
from csv import DictReader
from itertools import islice
from analysis import Pair, analyze

parser = argparse.ArgumentParser()
parser.add_argument("csv", help="CSV with name,baseline,candidate columns")
args = parser.parse_args()

try:
    with open(args.csv, encoding="utf-8", newline="") as source:
        rows = [Pair(row["name"],int(row["baseline"]),int(row["candidate"])) for row in islice(DictReader(source),17)]
    result = analyze(rows)
except (OSError, KeyError, ValueError) as error:
    parser.error(str(error))
print(f"{len(rows)} pairs; mean {float(result.mean):+.3f}; exact p={result.p_value}; "
      f"bootstrap range {', '.join(f'{float(item):+.3f}' for item in result.bootstrap)}")
