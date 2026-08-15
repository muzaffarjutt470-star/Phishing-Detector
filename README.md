# Phishing Detector

## Project #1 — Phishing URL Detection using Machine Learning

**Developed by:** MUZAFFAR MUSHTAQ

A machine-learning based cybersecurity project designed to analyze URLs and determine whether they are likely to be **legitimate** or **phishing** URLs.

## Features

* Phishing URL detection
* URL feature extraction
* Machine-learning model training
* Realistic dataset support
* Prediction with confidence score
* Confusion matrix visualization
* Feature importance visualization
* Saved trained models using Joblib

## Technologies Used

* Python
* Machine Learning
* Pandas
* NumPy
* Scikit-learn
* Joblib
* Matplotlib
* Kali Linux
* Git & GitHub

## Project Structure

```text
phishing-detector/
├── data/
│   ├── dataset.csv
│   └── realistic/
│       ├── url_features_clean.csv
│       └── url_features_extracted1.csv
│
├── models/
│   ├── phishing_detector.joblib
│   └── phishing_detector_realistic.joblib
│
├── src/
│   ├── clean_dataset.py
│   ├── create_dataset.py
│   ├── create_graphs.py
│   ├── detector.py
│   ├── features.py
│   ├── train.py
│   └── train_realistic.py
│
├── confusion_matrix.png
├── feature_importance.png
└── README.md
```

## How It Works

The project extracts useful characteristics from a URL and uses a trained machine-learning model to classify the URL.

The detector produces a result such as:

```text
Likely Legitimate URL
Confidence: 90.00%
```

The prediction is based on the URL features learned by the trained model.

## Installation

Clone the repository:

```bash
git clone https://github.com/mushtaqmuzaffar875-a11y/phishing-detector.git
```

Enter the project directory:

```bash
cd phishing-detector
```

Install the required Python packages:

```bash
pip install pandas numpy scikit-learn joblib matplotlib
```

## Running the Detector

From the project directory, run:

```bash
python3 src/detector.py
```

Enter a URL when prompted.

The detector will analyze the URL and display the classification and confidence score.

## Model Training

The project contains scripts for creating datasets and training the machine-learning models.

Example:

```bash
python3 src/train.py
```

For the realistic dataset:

```bash
python3 src/train_realistic.py
```

## Visualizations

The project includes:

* `confusion_matrix.png` — model classification performance visualization
* `feature_importance.png` — shows which URL features contribute most to the model's decisions

## Security Purpose

This project is intended for **educational and defensive cybersecurity purposes**. It demonstrates how machine learning can be applied to identify potentially malicious or phishing URLs.

It should not be considered a replacement for professional security systems, browser protection, email security, or threat-intelligence services.

## Author

**MUZAFFAR MUSHTAQ**

Cybersecurity / Computer Science Student

## Project

**Project #1: Phishing URL Detection using Machine Learning**

Built and tested in a Kali Linux environment.

## License

This project is provided for educational purposes.
