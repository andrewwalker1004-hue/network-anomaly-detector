# Network Anomaly and Threat Detector

A detector that learns what normal network traffic looks like and flags traffic that does not.

**Status:** milestone 2 (Baseline Model) done. Next: scoring live or replayed traffic

## Roadmap

1. Pick a public network dataset and explore it
2. Baseline anomaly model, with measured precision and recall
3. Score live or replayed traffic (on a network I own)
4. Alerts and a small dashboard
5. Tests, results and a demo video

## Dataset

[CICIDS2017](https://www.unb.ca/cic/datasets/ids-2017.html), from the Canadian Institute for Cybersecurity.
Five days of lab traffic: Monday is benign only, Tuesday to Friday mix in labelled attacks
(brute force, DoS, web attacks, infiltration, botnet, port scan, DDoS).

Why this one:

- A benign-only day lets an anomaly model learn "normal" without seeing attacks.
- The labels let precision and recall be measured.
- It ships as per-connection ("flow") features in CSV, so packet captures are not needed.
- It is widely used, so results can be compared.

Known limits: it is simulated lab traffic from 2017, and
[Engelen et al. (2021)](https://doi.org/10.1109/SPW53761.2021.00009) reported errors in how
flows were built and labelled. Scores here will not carry straight over to a real network.

Citation: I. Sharafaldin, A. H. Lashkari and A. A. Ghorbani, "Toward Generating a New Intrusion
Detection Dataset and Intrusion Traffic Characterization", ICISSP 2018.

## Setup

```bash
python3.12 -m venv .venv
./.venv/bin/pip install -r requirements.txt
```

Download these two files into `data/raw/` (not committed). They come from
[c01dsnap/CIC-IDS2017](https://huggingface.co/datasets/c01dsnap/CIC-IDS2017), a third-party copy
of the dataset on Hugging Face (the official download is behind a form on the UNB page):

- `Monday-WorkingHours.pcap_ISCX.csv` (177 MB)
- `Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv` (77 MB)

Then run:

```bash
./.venv/bin/python src/my_explore.py
./.venv/bin/python src/train.py
```

## Exploration findings

- The Friday file has 225,745 flows: 128,027 DDoS attack flows and 97,718 normal.
- Problem I found: 34 rows had infinite or missing values.
- I removed those rows because only 2 of 128,027 attack flows were in them.

## Baseline model results

Model: Isolation Forest, trained only on Monday traffic and tested on Friday traffic.

| Trees | Precision | Recall |
|---|---|---|
| 500 | 78% | 63.5% |

- With 100 trees, recall ranged from 18% to 63.6% across three random seeds.
- With 500 trees, recall stayed at 63.5% across all three seeds.
- Limits: the model still misses about one third of attacks, and I chose the number of trees using the test data.

## Smaller model for live traffic

Live scoring needs features I can calculate myself, so I cut the model from 78 features to 6.

| Features | Precision | Recall |
|---|---|---|
| 78 | 78% | 63.5% |
| 6 | 37% | 16.8% |
| 7 (added packets per second) | 36% to 42% | 12.6% to 16.7% |

- The smaller model is much less likely at catching attacks.
- A likely reason: it judges one flow at a time, and a flood shows up in many flows at once.
- The 78-feature results come from an earlier commit.