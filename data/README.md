# Dataset Description

This directory contains vibration recordings and extracted features
for the rotating-machinery condition-monitoring project.

## Training Data

- normal_clean.csv, normal_run2.csv, normal_run3.csv:
  recordings labelled NORMAL.
- abnormal_run1.csv, abnormal_run2.csv, abnormal_run3.csv:
  recordings labelled ABNORMAL.
- vibration_features_clean.csv:
  extracted six-feature dataset used for model training.

## Independent Test Data

- independent_test_NORMAL_20261015_015231.csv
- independent_test_ABNORMAL_20261015_020235.csv

These recordings were kept separate from the original training-feature
dataset and used for preliminary independent-recording evaluation.

## Features

- X-axis RMS and peak-to-peak acceleration
- Y-axis RMS and peak-to-peak acceleration
- Z-axis RMS and peak-to-peak acceleration

## Limitations

The dataset represents one experimental motor setup and two controlled
conditions. It does not establish generalization to other machines or
all operating conditions.
