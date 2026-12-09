"""Mean, sample SD and CV for a list of run times.
Usage: python stats.py 18.12 17.18 17.73
"""
import sys, statistics as st

vals = [float(v) for v in sys.argv[1:]]
if len(vals) < 2:
    sys.exit("give at least two numbers")
m, sd = st.mean(vals), st.stdev(vals)  # sample SD (n-1)
print(f"n={len(vals)} mean={m:.2f} sample_sd={sd:.2f} cv={sd/m*100:.1f}%")
