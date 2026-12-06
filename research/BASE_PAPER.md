# Base Paper Analysis

## 1. Bibliographic details

- **Title:** Artificial intelligence of things based approach for anomaly detection in rotating machines
- **Authors:** Tauheed Mian, Anurag Choudhary, S. Fatima, and B. K. Panigrahi
- **Journal:** *Computers & Electrical Engineering*
- **Volume / issue:** Volume 109, Part A
- **Publication:** July 2023
- **Article number:** 108760
- **DOI:** [10.1016/j.compeleceng.2023.108760](https://doi.org/10.1016/j.compeleceng.2023.108760)
- **Publisher page:** [Elsevier ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0045790623001842)
- **Publication type:** Journal article (Elsevier), **not an IEEE publication**.

The bibliographic details and the abstract-level technical summary below were checked against the publisher's ScienceDirect record.

## 2. Why this paper is selected as the project's primary base paper

This paper is a close methodological reference because it combines:
- vibration-based anomaly detection for rotating machinery;
- an MPU6050 accelerometer;
- Raspberry Pi 4B as an edge device;
- machine-learning classification using extracted vibration features; and
- deployment of the selected model on the edge device.

These elements overlap directly with the project's experimental platform: a Raspberry Pi 4, a GY-521 breakout board marked MPU-6050, vibration acquisition, statistical feature extraction, and local ML inference.

The paper is therefore a suitable **methodological base/reference**, but it must not be described as the exact system replicated by the project.

## 3. Publisher-confirmed summary of the paper

The authors propose an Artificial Intelligence of Things (AIoT) framework for vibration-based anomaly detection in rotating machines. The abstract states that vibration signals are acquired using a low-cost MPU6050 accelerometer, with a Raspberry Pi 4B serving as the edge device. The approach uses an edge-centric machine-learning framework, and the abstract identifies Support Vector Machine (SVM) as the model used for effective edge implementation.

The paper reports experimental validation on three types of rotating-machine testbeds:
1. gear test rig;
2. bearing test rig; and
3. induction motor.

A dedicated web-based platform is also described for communication with the edge device and remote real-time monitoring/control.

## 4. Methodology details confirmed from the publisher's available page

The publisher's page describes the following high-level sequence:

1. Acquire vibration signals from rotating machinery.
2. Extract features from the vibration data.
3. Train and evaluate four prevalent classification models locally.
4. Select a model for edge deployment, considering both classification performance and computational burden.
5. Deploy the selected model on the Raspberry Pi edge device.
6. Use the AIoT/web platform for remote monitoring and control.

**Important source limitation:** The publicly available publisher page excerpt confirms that four classifiers are evaluated, but the excerpt inspected for this record does not expose the complete classifier list, exact feature definitions, sampling settings, dataset sizes, train/test protocol, or detailed numerical results. Those specifics are intentionally not guessed here. They should be filled in only after checking the full paper/PDF.

## 5. Comparison with the implemented project

| Aspect | Mian et al. (2023) | Our implemented prototype |
|---|---|---|
| Main task | Vibration-based anomaly detection in rotating machines | Binary classification of two controlled rotating-disc conditions |
| Sensor | MPU6050 accelerometer | GY-521 breakout board marked MPU-6050 |
| Edge device | Raspberry Pi 4B | Raspberry Pi 4 |
| Experimental machinery | Gear rig, bearing rig, induction motor | 12 V DC motor with a rotating disc |
| Conditions | Multiple machine-specific anomaly/fault tasks; exact class definitions require full-paper verification | Balanced disc (NORMAL) and magnet-induced imbalance (ABNORMAL) |
| Feature processing | Extracted vibration features; exact definitions require full-paper verification | Six time-domain features: X/Y/Z RMS and peak-to-peak |
| Classifiers | Four models evaluated; SVM identified in the abstract as the edge implementation | Decision Tree, Random Forest, and RBF-SVM compared |
| Selected live model | SVM, as stated in the abstract | Random Forest selected for live inference; it did not outperform the other models in the reported grouped evaluation |
| Deployment | Edge inference plus dedicated web-based remote monitoring/control | Local inference on Raspberry Pi with terminal and 16×2 LCD output |
| Validation | Three rotating-machine testbeds | Six recordings: three per controlled condition |
| Reported performance | Exact numerical results not transcribed here; verify from full paper | All three compared models achieved 100% on the project's leave-one-recording-out evaluation; limited independent recordings mean this is preliminary evidence |

## 6. What the project can legitimately take from this paper

The paper supports the research rationale for:
- using low-cost inertial vibration sensing for rotating-machine monitoring;
- performing ML-based analysis on a Raspberry Pi edge device;
- extracting features before classification rather than necessarily running a large deep-learning model; and
- considering computational suitability alongside predictive performance when selecting an edge model.

It provides a relevant precedent for the sensor/edge-computing/ML architecture. It does **not** establish that our specific balanced-versus-magnet-imbalanced experiment, six-feature representation, model settings, or results are the same as those in the paper.

## 7. Differences and defensible project positioning

The implemented work is a smaller, controlled experimental prototype. Its abnormal condition is deliberately introduced by attaching magnets to the rotating disc to create imbalance. The model uses six statistical time-domain features and compares Decision Tree, Random Forest, and RBF-SVM using leave-one-recording-out validation.

The project's results should be described as classification of the two experimental conditions under the recorded setup. They should not be generalized to all rotating-machine faults, all operating speeds, industrial machinery, remaining useful life estimation, or predictive maintenance in the time-to-failure sense.

The paper's broader validation across gear, bearing, and induction-motor testbeds is a useful point of comparison, while the project's contribution is its implementation and evaluation of a compact, reproducible balanced/unbalanced rotating-disc prototype on a Raspberry Pi.

## 8. Items to verify from the complete paper before final literature-review use

- Full author affiliations and final citation formatting.
- Exact four classifiers and their parameter settings.
- Exact vibration features and feature-selection procedure.
- Sensor mounting position/orientation and acquisition configuration.
- Sampling frequency, signal segmentation/windowing, and dataset size.
- Fault/anomaly classes used for each of the three testbeds.
- Training/testing split or cross-validation strategy.
- Exact performance metrics and results for each classifier/testbed.
- Why SVM was selected for edge deployment and any measured resource/latency values.
- Details of the web platform and communication protocol.

Do not cite any of these unverified details as facts until the full text has been inspected.

## 9. Reference

T. Mian, A. Choudhary, S. Fatima, and B. K. Panigrahi, “Artificial intelligence of things based approach for anomaly detection in rotating machines,” *Computers & Electrical Engineering*, vol. 109, Part A, Art. no. 108760, Jul. 2023, doi: [10.1016/j.compeleceng.2023.108760](https://doi.org/10.1016/j.compeleceng.2023.108760).

### Source checked

Elsevier ScienceDirect publisher record: https://www.sciencedirect.com/science/article/pii/S0045790623001842
