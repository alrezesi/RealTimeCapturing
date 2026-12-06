# 👁️ Real-Time Object Recognition

### 🚀 Real-Time Computer Vision & Deep Learning with Python

[![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green?logo=opencv&logoColor=white)](https://opencv.org/)
[![Keras](https://img.shields.io/badge/Keras-Deep%20Learning-red?logo=keras&logoColor=white)](https://keras.io/)
[![MobileNetV2](https://img.shields.io/badge/Model-MobileNetV2-orange)](https://keras.io/api/applications/mobilenet/)

**RealTimeCapturing** is a Python-based real-time object recognition application that uses your webcam and deep learning to identify objects in live video streams. Powered by Google's MobileNetV2 architecture and OpenCV, it processes video frames, predicts the most likely object categories, and displays confidence scores directly on the screen.

---

## ✨ Features

- 📷 **Live Webcam Capture:** Captures real-time video using OpenCV.
- 🧠 **Deep Learning Recognition:** Uses the pre-trained MobileNetV2 model with ImageNet weights.
- ⚡ **Real-Time Processing:** Analyzes incoming video frames continuously.
- 🎯 **Top-3 Predictions:** Displays the three most likely object classifications.
- 📊 **Confidence Scores:** Shows prediction confidence for each recognized category.
- 🖥️ **Live Visualization:** Renders recognition results directly on the video stream.
- ⌨️ **Simple Controls:** Press `Q` to stop the application.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Webcam access and video processing |
| TensorFlow / Keras | Deep learning framework |
| MobileNetV2 | Pre-trained image classification model |
| NumPy | Numerical operations and image preprocessing |
| ImageNet | Pre-trained model dataset |

## 🧠 How It Works

The application follows a simple real-time computer vision pipeline:

1. **Video Capture:** OpenCV accesses the webcam and captures live frames.
2. **Image Resizing:** Each frame is resized to `224 × 224` pixels.
3. **Preprocessing:** The frame is prepared using MobileNetV2 preprocessing.
4. **Model Inference:** MobileNetV2 analyzes the image and generates predictions.
5. **Classification:** The three highest-confidence predictions are extracted.
6. **Visualization:** Object labels and confidence scores are displayed on the live video.
7. **Termination:** Press `Q` to exit and release system resources.

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/alrezesi/RealTimeCapturing.git
```

### 2. Navigate to the Project Directory

```bash
cd RealTimeCapturing
```

### 3. Install Dependencies

```bash
pip install numpy opencv-python tensorflow
```

## ▶️ Usage

Run the application using:

```bash
python RealTimeCapturing.py
```

Make sure your webcam is connected and accessible.

The application will automatically initialize the MobileNetV2 model and start capturing video.

**Press `Q` to quit the application.**

## 📂 Project Structure

```text
RealTimeCapturing/
│
├── RealTimeCapturing.py   # Main application
├── README.md              # Project documentation
└── .idea/                 # IDE configuration
```

## ⚙️ Model Information

**MobileNetV2** is a lightweight convolutional neural network designed for efficient image classification.

This project uses the ImageNet-pretrained version of MobileNetV2, which supports classification across 1,000 categories.

The model receives a preprocessed image and returns the most probable classification labels along with their prediction scores.

## 🔮 Future Improvements

Potential enhancements for future versions include:

- 🚀 GPU acceleration for faster inference.
- 🎥 Video file input support.
- 📦 Custom object detection models.
- 📈 FPS monitoring and performance optimization.
- 🎨 Improved graphical user interface.
- 🔍 Support for custom-trained datasets.
- 📱 Deployment on edge devices.

## ⚠️ Notes

- A working webcam is required.
- An internet connection may be required on the first run to download pretrained model weights.
- The current implementation performs image classification, not object localization or bounding-box detection.
- Recognition accuracy depends on lighting conditions, camera quality, and the input image.

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome!

Feel free to fork this repository, submit pull requests, or open issues.

## 👨‍💻 Author

**Alireza Eskandari**

GitHub: [@alrezesi](https://github.com/alrezesi)

Project: [RealTimeCapturing](https://github.com/alrezesi/RealTimeCapturing)

---

**Built with ❤️ using Python, OpenCV, and Deep Learning.**
