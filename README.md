# Eggplant Crop Damage Detection on Raspberry Pi 5

A YOLO11n-based computer vision system for detecting eggplant crop damage, deployed on a Raspberry Pi 5 using NCNN for edge inference.

## Overview

This project focuses on deploying a custom-trained YOLO11n object detection model on a Raspberry Pi 5 for eggplant crop damage detection.

The system uses NCNN for optimized model inference, OpenCV for image processing, and a USB webcam for image acquisition.

The repository contains the trained model, Python implementation, deployment requirements, and hardware documentation.

![image alt](https://github.com/rozudev/crop-damage-detection_raspberry-pi/blob/main/system%20architecture/vPUTFgqC.jpg?raw=true)

## Features

- Custom-trained YOLO11n model for eggplant crop damage detection.
- NCNN model deployment for edge AI inference.
- Raspberry Pi 5 integration.
- USB webcam image acquisition.
- OpenCV-based image processing.
- Touchscreen-supported hardware setup.

## Hardware Requirements

| Component | Specification |
|---|---|
| Single-board computer | Raspberry Pi 5 (4GB RAM) |
| Camera | USB Webcam (1080p) |
| Display | LAFVIN 5-inch IPS DSI Touchscreen |
| Cooling | Raspberry Pi Active Cooler |
| Enclosure | Raspberry Pi 5 3D-printed case |
| Cables | Raspberry Pi CSI and DSI flat cables |
| Power supply | Raspberry Pi 27W USB-C Power Supply or Custom LifePo4 battery pack |


## Software Requirements

- Raspberry Pi OS
- Python 3
- NCNN
- OpenCV
- Required Python packages listed in `requirements.txt`

Additional system-level dependencies may be required depending on your Raspberry Pi OS installation and camera configuration.

## Repository Structure

```text
crop-damage-detection_raspberry-pi/
│
├── raspi-yolo11/
│   ├── best2.2_ncnn_model/
│   ├── final_ncnn_model/
│   │
│   ├── prototype.py
│   ├── final-system.py
│   └── requirements.txt
│
├── system architecture/
│   └── Hardware documentation and images
│
├── README.md
├── LICENSE
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

Open a terminal on your Raspberry Pi and clone the repository.

```bash
git clone [https://github.com/rozudev/crop-damage-detection_raspberry-pi.git](https://github.com/rozudev/crop-damage-detection_raspberry-pi.git)
```

### 2. Navigate to the Project Directory

```bash
cd crop-damage-detection_raspberry-pi/raspi-yolo11
```

### 3. Create a Python Virtual Environment

Create a virtual environment with access to the system-installed Python packages.

```bash
python3 -m venv cv_env --system-site-packages
```

### 4. Activate the Virtual Environment

```bash
source cv_env/bin/activate
```

### 5. Install Dependencies

Upgrade pip:

```bash
pip install --upgrade pip
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Make sure the required system-level dependencies and camera interfaces are configured on your Raspberry Pi.

## Running the Detection System


### Final System

The final system integrates the custom-trained YOLO11n model exported to NCNN with the Raspberry Pi 5 deployment environment to perform eggplant crop damage detection.

Run:

```bash
python3 final-system.py
```


Ensure that the `final_ncnn_model` directory is available at the model path specified in the Python implementation.


### Custom-Trained YOLO11n Model

The primary prototype uses the custom-trained YOLO11n model exported to NCNN format.

Run:

```bash
python3 prototype.py
```

Ensure that the `best2.2_ncnn_model` directory is available at the model path specified in the Python implementation.

## Model Information

The primary detection prototype uses a custom-trained YOLO11n model exported to NCNN format.

The NCNN model files must remain together in their respective model directory, and the model paths in the Python scripts must match the actual directory structure.

The repository also contains a pretrained YOLO11n export for initial inference testing and additional model exports associated with development.


## System Architecture

The Eggplant Crop Damage Detection System is an integrated hardware–software prototype designed to assist in the visual inspection of eggplant (*Solanum melongena*) fruits.

The system follows an **Input–Processing–Output (IPO)** architecture:

1. **Input:** A PK-940HA Full HD 1080p autofocus webcam captures images of eggplant fruits.
2. **Processing:** A Raspberry Pi 5 (4 GB RAM) runs the Python application, OpenCV, and the trained YOLO11n model to perform local object detection.
3. **Output:** A 5-inch touchscreen displays the detected fruit conditions through bounding boxes, predicted class labels, and confidence scores.

The system identifies three classes:
- Healthy eggplant
- Fruit borer
- Fruit rot

### Hardware Components

- **Raspberry Pi 5 (4 GB RAM):** Main processing unit for running the detection application and YOLO11n model.
- **PK-940HA Webcam:** Captures images of eggplant fruits.
- **5-inch Touchscreen:** Displays detection results and provides the visual interface.
- **Portable Power System:** LiFePO4 battery-based power supply for portable operation.
- **Cooling System and Enclosure:** Supports heat management and protects the internal hardware.
- **MicroSD Card:** Stores the operating system, application files, dependencies, and trained model.

### Software Architecture

The prototype uses Python, OpenCV, and YOLO11n for image acquisition, processing, and object detection.

**Model development workflow:**
- **Roboflow:** Dataset organization, annotation, and augmentation.
- **Kaggle:** YOLO11n model training and evaluation.
- **Raspberry Pi 5:** Local model deployment and real-time inference.

The trained model is stored directly on the Raspberry Pi 5. Therefore, Roboflow and Kaggle are not required during normal system operation.

## Troubleshooting

**1. ModuleNotFoundError**

Check that the virtual environment is activated and that the required packages have been installed.

**2. Model loading errors**

Verify that the NCNN model files are present and that their paths match the configuration in the Python script.

**3. Camera initialization errors**

Check the webcam connection, camera permissions, and OpenCV camera configuration.

**4. Dependency installation errors**

Verify your Python version, Raspberry Pi OS compatibility, and system-level dependencies.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
