# DER Evaluation Tool

This folder contains tools to calculate the Diarization Error Rate (DER) using both `spyder-der` and `pyannote.metrics`.

## Setup

1. (Optional) Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the calculation scripts separately:

- For Spyder-DER:
  ```bash
  python3 calculate_spyder.py
  ```

- For Pyannote-DER:
  ```bash
  python3 calculate_pyannote.py
  ```

## Description of Metrics
- **Spyder-DER**: A fast, lightweight native Python/C++ implementation of the DER metric (installed via `spy-der`).
- **Pyannote-DER**: A comprehensive research library. The script provides:
    - **0ms collar**: Direct comparison without forgiveness window.
    - **250ms collar**: Industry standard (forgiving 250ms around each boundary).
    - **Error Breakdown**: Miss, False Alarm, and Speaker Confusion.
# SuryaDER
