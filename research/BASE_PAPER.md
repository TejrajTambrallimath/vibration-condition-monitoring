# Base Paper Analysis

## 1. Bibliographic details

- **Title:** Artificial intelligence of things based approach for anomaly detection in rotating machines
- **Authors:** Tauheed Mian, Anurag Choudhary, S. Fatima, and B. K. Panigrahi
- **Journal:** *Computers & Electrical Engineering*
- **Volume:** 109, Part A
- **Publication:** July 2023; available online 12 May 2023
- **Article number:** 108760
- **DOI:** [10.1016/j.compeleceng.2023.108760](https://doi.org/10.1016/j.compeleceng.2023.108760)
- **Publisher page:** [Elsevier ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0045790623001842)
- **Publication type:** Elsevier journal article, **not an IEEE publication**.

The bibliographic information and abstract are confirmed on the publisher's ScienceDirect record. A readable full-text extraction was also inspected on a third-party document-hosting page. Since that copy is not the publisher's own full-text delivery, verify equations, table values, and any OCR-affected passages against the official PDF before final submission.

## 2. Why this is the project's primary base paper

This paper is a close methodological reference because it combines vibration acquisition using an MPU6050, a Raspberry Pi 4B edge device, statistical feature extraction, machine-learning classification, and local edge deployment. These are strong points of overlap with our Raspberry Pi 4 + GY-521/MPU-6050 prototype.

It is a methodological reference, not an exact replication. The paper investigates gear, bearing, and induction-motor faults; our implementation investigates two deliberately created conditions on a small rotating-disc DC-motor rig.

## 3. Research problem and proposed approach

The authors motivate edge-based anomaly detection by noting the practical difficulties of model-based methods and the processing, latency, bandwidth, and data-handling burdens of sending continuous machine data to a remote cloud. Their proposed AIoT approach performs vibration-based data acquisition, feature extraction, and classification at the edge, while communicating decisions and machine status to a dedicated web-based platform.

The paper lists three main contributions:
1. Design and deployment of an AIoT framework for real-time anomaly detection in rotating machines.
2. Validation on a gear test rig, bearing test rig, and induction motor.
3. Real-time anomaly detection and health monitoring through the AIoT system.

## 4. Classifiers and extracted features

### Classifiers

The full-text extraction identifies four classifiers:
- Naive Bayes (NB)
- Weighted k-nearest neighbours (weighted k-NN)
- Recurrent neural network (RNN)
- Support Vector Machine (SVM)

The SVM uses an RBF kernel. The extracted text reports a box-constraint value of 1. The RNN is described with a softmax output, ReLU activation, Adam optimizer, and 50 training epochs; the learning-rate value in the available text is OCR-corrupted and is not reproduced here.

The paper selects SVM for edge deployment, citing its accuracy and lower computational complexity. This is the paper's selection rationale; it does not mean SVM is necessarily the best model for every rotating-machine dataset.

### Statistical feature set

The paper defines nine statistical features:
1. Mean
2. RMS
3. Minimum
4. Maximum
5. Standard deviation
6. Kurtosis
7. Skewness
8. Peak-to-peak value
9. Energy

The web platform displays these nine statistical features as health indicators. The paper's feature set is therefore broader than the six features used in our final model.

## 5. Hardware and data acquisition

The paper reports:
- Raspberry Pi 4B as the edge device (the text specifies a 4 GB model).
- MPU6050 MEMS accelerometer communicating over I²C.
- Accelerometer range selected as ±4 g.
- Vibration acquired in the radial direction (uniaxial).
- Sensor calibrated before data acquisition.
- A thin adhesive beeswax layer used to mount the accelerometer firmly to the measuring surface.
- Relay module used to switch the machine ON/OFF remotely.

The experiments cover three laboratory testbeds:
- Gear test rig (GTR): a gear driven by a three-phase induction motor; the fault condition is a worn gear tooth.
- Bearing test rig (BTR): a bearing setup with healthy and multiple bearing fault conditions.
- Induction motor (IM): healthy and multiple motor fault conditions.

The three speed settings are 1140 rpm (19 Hz), 1380 rpm (23 Hz), and 1740 rpm (29 Hz). The paper states that these were selected to avoid overlap with the 50 Hz supply frequency. Data are acquired for 240 seconds per condition, with 40,000 uniaxial vibration samples per condition.

## 6. Validation and reported results

The paper states that 20% of the data is used for testing, corresponding to 1,142 samples of each class in the described classification setup. It evaluates precision, recall, F1-score, specificity, Matthews correlation coefficient (MCC), and Cohen's kappa.

The reported results include:
- **Gear test rig:** binary healthy/faulty gear classification; SVM results are reported as 100% across the three speed settings.
- **Bearing test rig:** multi-class accuracy range reported as 91%–99% across the three speeds.
- **Induction motor:** multi-class accuracy range reported as 93%–99% across the three speeds.

SVM is selected for edge deployment based on the authors' reported accuracy and lower computational complexity. Do not interpret the gear result as 100% accuracy on every bearing or motor fault class.

## 7. Comparison with our implemented prototype

| Aspect | Mian et al. (2023) | Our implemented prototype |
|---|---|---|
| Main objective | AIoT vibration-based anomaly detection across rotating machines | Binary classification of two controlled rotating-disc conditions |
| Sensor | MPU6050 | GY-521 breakout board marked MPU-6050 |
| Edge computer | Raspberry Pi 4B | Raspberry Pi 4 |
| Measurement direction | Radial, uniaxial | Three axes (X, Y, Z) |
| Test equipment | Gear rig, bearing rig, induction motor | 12 V DC motor with rotating disc |
| Abnormal conditions | Worn gear tooth, bearing faults, induction-motor faults | Magnets attached to rotating disc to introduce imbalance |
| Speed evaluation | 1140, 1380, and 1740 rpm | Final dataset collected at 30% PWM; actual RPM not measured |
| Data duration/volume | 240 s and 40,000 samples per condition (as reported) | Six recordings, 60 s and 6,000 samples each |
| Features | Nine statistical features | Six time-domain features: X/Y/Z RMS and peak-to-peak |
| Models compared | NB, weighted k-NN, RNN, SVM | Decision Tree, Random Forest, RBF-SVM |
| Edge model | SVM | Random Forest |
| Edge output | Web platform, remote monitoring/control, relay-based machine trip | Local Raspberry Pi inference, terminal and 16×2 LCD status |
| Validation | 20% test split reported; three speeds and three machine testbeds | Leave-One-Group-Out validation by recording; six recordings, three per class |
| Performance | Gear binary classification 100%; bearing 91%–99%; motor 93%–99% | All three compared models reported 100% on the current grouped evaluation; only three independent recordings per class |

## 8. What is transferable to our work

The following ideas provide a sound methodological foundation:
- vibration sensing with a low-cost MEMS accelerometer;
- edge acquisition and local inference on Raspberry Pi;
- statistical feature extraction before classification;
- comparison of multiple classifiers before selecting a deployable model; and
- evaluating edge suitability in addition to classification accuracy.

Our work adapts the broad acquisition → feature extraction → classification → edge decision pipeline to a simpler controlled imbalance experiment.

## 9. Differences and defensible project positioning

Our prototype does not reproduce the paper's complete AIoT platform, three test rigs, multi-class fault diagnosis, nine-feature set, or remote relay-control architecture. It focuses on a controlled balanced/unbalanced rotating disc, three-axis data, six time-domain features, and local display of the predicted condition.

The project's results should be described as classification of two experimental conditions under the recorded setup. They do not establish diagnosis of all rotating-machine faults, generalisation across machine types or speeds, remaining useful life estimation, or predictive maintenance in the time-to-failure sense.

The paper's broader validation across gear, bearing, and induction-motor testbeds is an important difference. The project can be positioned as a compact, reproducible educational prototype that implements a related edge vibration-ML pipeline with a different experimental fault condition and evaluation protocol.

## 10. Points to verify against the official publisher PDF

Before final paper submission, check the official PDF for:
- exact definitions/equations and implementation of the nine statistical features;
- exact class labels and fault configurations for the bearing and induction-motor datasets;
- full details of the sampling and sensor acquisition code;
- whether the stated 20% split is applied independently for each speed/condition in every experiment;
- exact per-class confusion matrices and table values (some third-party OCR output is garbled);
- exact RNN learning rate and other hyperparameters;
- measured inference time, memory, and computational burden, if reported;
- details of the web platform and its communication protocol.

Do not add unverified numerical or implementation details to the literature review.

## 11. Reference

T. Mian, A. Choudhary, S. Fatima, and B. K. Panigrahi, “Artificial intelligence of things based approach for anomaly detection in rotating machines,” *Computers & Electrical Engineering*, vol. 109, Part A, Art. no. 108760, Jul. 2023, doi: [10.1016/j.compeleceng.2023.108760](https://doi.org/10.1016/j.compeleceng.2023.108760).

### Sources checked

- Elsevier ScienceDirect publisher record: https://www.sciencedirect.com/science/article/pii/S0045790623001842
- Full-text text extraction hosted by Studocu (third-party copy; verify OCR-sensitive details against the official PDF): https://www.studocu.com/pe/document/universidad-peruana-de-ciencias-aplicadas/seminario-de-investigacion-academica-ii/aiot-based-anomaly-detection-in-rotating-machines-cse-109/132418995
