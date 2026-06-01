# Autism Screening Predictor

This is a Python Tkinter desktop app that uses a trained machine learning pipeline to predict whether autism traits are likely based on AQ-10 answers and demographic inputs.

This project is for educational and demonstration purposes only. It should not be used as a medical diagnosis tool.

## Project Files

```text
tkinter_autism.py          Main desktop application
autism_pipeline.joblib     Trained machine learning model
retrain_pipeline.ipynb     Notebook used to train the model
autism_screening.csv       Dataset used for training
requirements.txt           Python dependencies
.gitignore                 Files and folders ignored by Git
```

## Features

* Desktop app built with Python Tkinter
* Uses AQ-10 screening questions
* Accepts demographic inputs such as age, gender, ethnicity, country, and family ASD history
* Loads a trained machine learning pipeline
* Shows prediction result with confidence score
* Includes model file verification using SHA256 hash

## How to Run

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd YOUR_REPOSITORY_FOLDER
```

Replace `YOUR_REPOSITORY_URL` with your GitHub repo link.

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the App

```bash
python tkinter_autism.py
```

## Requirements

The main dependencies are:

```text
pandas
scikit-learn
joblib
```

Tkinter usually comes installed with Python on Windows.

## Model File Security

This project uses a trained machine learning model saved as:

```text
autism_pipeline.joblib
```

The app checks the model file before loading it by using a SHA256 hash.

A SHA256 hash is like a fingerprint for a file. If the model file changes, the hash changes too. This helps confirm that the app is loading the correct model file and not a modified or unsafe one.

The expected hash is stored inside `tkinter_autism.py`:

```python
EXPECTED_SHA256 = "ca6a97469b10c4cc5b81a5a57bbc25f494308800c72d092dcf7957120c008de5"
```

Expected SHA256:

```text
ca6a97469b10c4cc5b81a5a57bbc25f494308800c72d092dcf7957120c008de5
```

Before the app loads the model, it compares the current file hash with the expected hash.

If both hashes match, the model loads.

If the hashes do not match, the app stops and shows an error. This protects users from accidentally loading a changed `.joblib` file.

Do not load `.joblib` or `.pkl` files from unknown sources. These files can be unsafe if they come from someone you do not trust.

## Dataset Note

The dataset used in this project contains autism screening and demographic information.

Before uploading `autism_screening.csv` to a public GitHub repository, make sure the dataset is public, allowed for academic use, and does not contain private personal information.

If the dataset is not required for submission, you should keep it out of the public repository.

## Medical Disclaimer

This autism screening tool is for educational and demonstration purposes only.

It is not a medical diagnosis.

The results should not be used to confirm or rule out autism. A proper assessment should be done by a qualified healthcare professional, psychologist, psychiatrist, or medical specialist.

If you have concerns about autism traits, development, behavior, or mental health, please seek professional advice.

## Important Notes

* This project does not use API keys.
* This project does not require internet access to run.
* The model file should only be replaced with a model you trained yourself.
* The app is intended for learning, coursework, and machine learning demonstration.

## License

This project is for educational use.

Add a license file if you plan to make the project public or allow others to reuse the code.
