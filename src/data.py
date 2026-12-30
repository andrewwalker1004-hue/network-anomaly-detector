import pandas as pd
import numpy as np
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
FRIDAY = PROJECT / "data" / "raw" / "Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv"
MONDAY = PROJECT / "data" / "raw" / "Monday-WorkingHours.pcap_ISCX.csv"

FEATURES = [
    "Destination Port",
    "Flow Duration",
    "Total Fwd Packets",
    "Total Backward Packets",
    "Total Length of Fwd Packets",
    "Total Length of Bwd Packets",
    "Packets Per Second"
]

def load_flows(path):
    """Read a CSV file from path and return a table of flows"""
    flows = pd.read_csv(path)
    flows.columns = flows.columns.str.strip()
    return flows


def clean_flows(flows):
    """Return the flows without rows that have infinite or missing values"""
    flows = flows.replace([np.inf, -np.inf], np.nan)
    return flows.dropna()

def add_speed(flows):
    """Return the flows with a Packets Per Second column added."""
    total = flows["Total Fwd Packets"] + flows["Total Backward Packets"]
    seconds = flows["Flow Duration"] / 1_000_000
    flows["Packets Per Second"] = total / seconds
    return flows