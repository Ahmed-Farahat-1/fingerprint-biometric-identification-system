# Phase 1: Fingerprint Discovery Report

## 1. Project Purpose
The purpose of this project is biometric identification. It classifies fingerprint images into 20 specific categories (mapping to individual fingers, e.g., Left Index Finger, Right Thumb, etc.). 

## 2. Actual Architecture
*   **Type:** Convolutional Neural Network (CNN)
*   **Layers:** 4 Conv2D + MaxPooling blocks -> Flatten -> Dropout(0.5) -> Dense(512) -> Dense(20, Softmax).
*   **Training Strategy:** Curriculum Learning. The model is sequentially trained on Easy, Medium, and Hard altered datasets, saving intermediate weights (`easy_weights.h5`, `medium_weights.h5`) and utilizing selective layer freezing/unfreezing.

## 3. Model Reality Check
Unlike the OCR project, the Fingerprint project contains **real, saved model weights** (`final_weights.h5`). The architecture in the notebook aligns with standard image classification approaches and appears functionally complete.

## 4. Current Readiness
*   **Data Pipeline:** Uses `ImageDataGenerator` with dynamic directory restructuring based on string parsing of filenames to create labels.
*   **Inference:** A basic `plot_im` matplotlib function exists, but no standalone inference pipeline or API wrapper exists.

## 5. Missing Components
*   No standalone `train.py` or `predict.py`.
*   No web API or frontend for a portfolio demonstration.
*   No `requirements.txt`.
*   The raw dataset organization script is hardcoded to the original developer's local absolute path (`C:\Users\asamy\anaconda3\...`), which will immediately break on any other machine.

## 6. Risk Level
**MEDIUM**. The underlying model and weights are intact and functional, but the data pipeline contains hardcoded local paths that need severe refactoring for reproducibility.
