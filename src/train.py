from data import FRIDAY, MONDAY, load_flows, clean_flows
from sklearn.ensemble import IsolationForest

monday = clean_flows(load_flows(MONDAY))
X_train = monday.drop(columns="Label")

friday = clean_flows(load_flows(FRIDAY))
X_test = friday.drop(columns="Label")

def evaluate(train_table, test_table):
    model = IsolationForest(random_state=42)
    model.fit(train_table)

    monday_flags = model.predict(train_table)
    print((monday_flags == -1).sum())

    test_flags = model.predict(test_table)
    print(friday[test_flags == -1]["Label"].value_counts())

print("Dog A: all clues")
evaluate(X_train, X_test)

print("Dog B: no port")
evaluate(X_train.drop(columns="Destination Port"), X_test.drop(columns="Destination Port"))