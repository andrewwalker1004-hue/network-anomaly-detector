from data import FRIDAY, MONDAY, load_flows, clean_flows
from sklearn.ensemble import IsolationForest

monday = clean_flows(load_flows(MONDAY))
X_train = monday.drop(columns="Label")

friday = clean_flows(load_flows(FRIDAY))
X_test = friday.drop(columns="Label")

print(monday.shape)
print(X_train.shape)

model = IsolationForest(random_state=42)
model.fit(X_train)

flags = model.predict(X_train)
print((flags == -1).sum())

test_flags = model.predict(X_test)
print(friday[test_flags == -1]["Label"].value_counts())