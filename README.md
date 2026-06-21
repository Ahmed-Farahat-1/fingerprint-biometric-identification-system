# Biometric Fingerprint Classifier

An advanced, curriculum-trained Convolutional Neural Network (CNN) designed to classify altered and degraded fingerprints into distinct biometric identities. 

## The Problem
Fingerprint recognition systems frequently struggle with degraded inputs—whether due to poor scanner quality, physical alterations, or partial prints. This project aims to build a highly robust classifier capable of identifying specific fingers even under varying levels of image alteration.

## Architecture
The system employs a Custom 4-Block CNN with the following training strategy:
*   **Curriculum Learning:** The model is trained in phases of increasing difficulty using the SOCOFing (Sokoto Coventry Fingerprint) dataset.
*   **Phase 1 (Easy):** Trains entirely on `Altered-Easy` prints.
*   **Phase 2 (Medium):** Freezes base layers and fine-tunes on `Altered-Medium`.
*   **Phase 3 (Hard):** Unfreezes all layers for global fine-tuning on `Altered-Hard` prints.

## Use Cases
*   **Security & Authentication:** Enhancing the fault tolerance of physical biometric scanners.
*   **Forensic Analysis:** Assisting in the identification of partial or deliberately altered prints from crime scenes.

## Current State
The underlying model architecture and weights (`final_weights.h5`) have been successfully trained and verified. The codebase is currently undergoing a refactor into a modular API architecture.

## Business Value
By utilizing Curriculum Learning, this model achieves higher accuracy on edge-case data than standard single-pass training, directly reducing false-rejection rates (FRR) in biometric access control systems.

## Known Limitations
*   The raw training scripts contain hardcoded local file paths.
*   The current inference system is bound to a Jupyter Notebook and lacks a standalone API.

## Future Demo
A live, interactive web application is planned for this repository. It will allow users to upload degraded fingerprint images and receive instant biometric classifications via a FastAPI backend.
