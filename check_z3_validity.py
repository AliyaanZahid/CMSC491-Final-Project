import pandas as pd
from z3 import Solver, parse_smt2_string, Z3Exception, sat, unsat, unknown

CSV_PATH = r"c:\Users\pham6\Downloads\Dataset - CSP's - Scheduling and timetabling constraints.csv"


def check_program(prog_text: str):
    """
    Returns (status, error_message)
    status ∈ {"parse_error", "sat", "unsat", "unknown", "solver_error"}
    """
    try:
        # Parse SMT-LIB text into Z3 AST
        ast = parse_smt2_string(prog_text)
    except Z3Exception as e:
        return "parse_error", str(e)

    try:
        s = Solver()
        for a in ast:
            s.add(a)
        res = s.check()
    except Z3Exception as e:
        return "solver_error", str(e)

    if res == sat:
        return "sat", ""
    elif res == unsat:
        return "unsat", ""
    elif res == unknown:
        return "unknown", ""
    else:
        return "solver_error", f"Unexpected result: {res}"

def main():
    df = pd.read_csv(CSV_PATH)

    statuses = []
    errors = []

    for i, row in df.iterrows():
        prog = row["Program"]
        status, err = check_program(prog)
        statuses.append(status)
        errors.append(err)

        # Optional: print progress
        print(f"[{i+1}/{len(df)}] status={status}")

    df["z3_status"] = statuses
    df["z3_error"] = errors

    # Save extended CSV with Z3 results
    out_path = "Dataset_with_z3_results.csv"
    df.to_csv(out_path, index=False)
    print(f"\nSaved results to {out_path}")

    # High-level summary
    from collections import Counter
    counts = Counter(statuses)
    print("\nSummary:")
    for k, v in counts.items():
        print(f"  {k:12s}: {v}")
    print(f"  total       : {len(df)}")

if __name__ == "__main__":
    main()
