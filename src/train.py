from data import FRIDAY, MONDAY, FEATURES, add_speed, load_flows, clean_flows
from sklearn.ensemble import IsolationForest

monday = clean_flows(add_speed(load_flows(MONDAY)))
X_train = monday[FEATURES]

friday = clean_flows(add_speed(load_flows(FRIDAY)))
X_test = friday[FEATURES]

def evaluate(train_table, test_table, seed):
    model = IsolationForest(n_estimators=500, random_state=seed)
    model.fit(train_table)

    monday_flags = model.predict(train_table)
    print((monday_flags == -1).sum())

    test_flags = model.predict(test_table)
    print(friday[test_flags == -1]["Label"].value_counts())

for seed in [42, 7, 123]:
    print("Seed", seed)
    evaluate(X_train, X_test, seed)