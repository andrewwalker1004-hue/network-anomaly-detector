from data import FRIDAY, MONDAY, load_flows, clean_flows
import numpy as np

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
