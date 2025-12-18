import pandas as pd

df = pd.read_csv("Dataset_with_z3_results.csv")

# Show only the rows that failed to parse
bad = df[df["z3_status"] == "parse_error"][["Problem ", "Program", "z3_error"]]
print(bad.to_string(index=False))
