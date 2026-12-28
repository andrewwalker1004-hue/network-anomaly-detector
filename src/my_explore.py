import pandas as pd
import numpy as np
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
FRIDAY = PROJECT / "data" / "raw" / "Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv"
MONDAY = PROJECT / "data" / "raw" / "Monday-WorkingHours.pcap_ISCX.csv"

def load_flows(path):
    flows = pd.read_csv(path)
    flows.columns = flows.columns.str.strip()
    return flows

def clean_flows(flows):
    flows = flows.replace([np.inf, -np.inf], np.nan)
    return flows.dropna()

flows = load_flows(FRIDAY)
print(flows.shape)
print(flows["Label"].value_counts())

monday = load_flows(MONDAY)
monday = clean_flows(monday)
print(monday["Label"].value_counts())


clean = clean_flows(flows)
print(flows.shape)
print(clean.shape)

numbers = monday.select_dtypes("number")
infinite = np.isinf(numbers).sum()
missing = numbers.isna().sum()

print(infinite[infinite > 0])
print(missing[missing > 0])
print(clean["Label"].value_counts())
