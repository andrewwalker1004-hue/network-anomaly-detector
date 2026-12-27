import pandas as pd
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
DATA = PROJECT / "data" / "raw" / "Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv"

def load_flows(path):
    flows = pd.read_csv(path)
    flows.columns = flows.columns.str.strip()
    return flows

flows = load_flows(DATA)
print(flows.shape)
print(flows["Label"].value_counts())

