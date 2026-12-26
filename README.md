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

## Hardware Architecture

The deployment setup consists of a Raspberry Pi 5 connected to a USB webcam and a 5-inch touchscreen display.

The Raspberry Pi handles image acquisition, image processing, and NCNN model inference.

Refer to the hardware documentation in the `system architecture` directory for the physical setup and component arrangement.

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
