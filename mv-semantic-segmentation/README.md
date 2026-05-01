# 🎯 Real-Time Semantic Segmentation System

A web-based semantic segmentation application using DeepLabV3 with ResNet50 backbone, built with PyTorch and Flask.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red.svg)
![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)

## 🎯 Overview

This project performs **pixel-wise image classification** using a pretrained DeepLabV3 model. It can segment images into 21 different classes (PASCAL VOC dataset) and provides both image upload and live webcam segmentation capabilities.

## ✨ Features

- **Image Upload Segmentation** - Upload any image for semantic segmentation
- **Live Webcam Segmentation** - Real-time segmentation via MJPEG streaming
- **21 Object Classes** - Person, car, dog, cat, and more
- **Color Overlay Visualization** - Easy-to-understand segmented output
- **Flask Web Interface** - Simple and intuitive UI

## 🧠 Model Details

| Property | Value |
|----------|-------|
| Architecture | DeepLabV3 |
| Backbone | ResNet50 |
| Dataset | PASCAL VOC |
| Classes | 21 (including background) |

## 🚀 Quick Start

```bash
pip install -r requirements.txt
python -m app.run
```

Open http://localhost:5000

## 📁 Project Structure

```
mv-semantic-segmentation/
├── app/
│   ├── __init__.py           # Flask app factory
│   ├── models/
│   │   └── segmentation.py   # DeepLabV3 wrapper
│   ├── routes/
│   │   ├── main.py           # Image upload route
│   │   └── live.py           # Webcam streaming
│   ├── templates/
│   └── static/
├── notebooks/
│   └── vision_demo.ipynb
├── requirements.txt
└── README.md
```

## 🎓 Academic

- **Institution:** Vidyalankar Institute of Technology, Mumbai
- **Course:** Machine Vision
- **Student:** Dhruv Patil (23102A0026)

## 📄 License

MIT License
