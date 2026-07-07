# 🎭 Face Recognition System using OpenCV & Python

<p align="center">

![Python](https://img.shields.io/badge/Python-3.14-blue?style=for-the-badge\&logo=python)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green?style=for-the-badge\&logo=opencv)
![NumPy](https://img.shields.io/badge/NumPy-Scientific%20Computing-orange?style=for-the-badge\&logo=numpy)
![License](https://img.shields.io/badge/License-MIT-success?style=for-the-badge)

</p>

## 📌 Overview

The **Face Recognition System** is an AI-powered desktop application developed using **Python** and **OpenCV**. It captures facial images through a webcam, trains an **LBPH (Local Binary Patterns Histograms)** recognition model, and performs **real-time face recognition**.

The system is designed to be lightweight, beginner-friendly, and suitable for academic projects while demonstrating the practical application of **Computer Vision** and **Artificial Intelligence**.

---

## ✨ Features

* 📸 Capture face images using a webcam
* 👤 Register multiple users
* 🧠 Train the LBPH Face Recognition model
* 🎥 Real-time face recognition
* ✅ Detect known users
* ❌ Identify unknown faces
* 📂 Organized dataset management
* ⚡ Fast and lightweight implementation
* 💻 Simple and easy-to-understand project structure

---

## 🛠️ Tech Stack

| Technology     | Purpose                      |
| -------------- | ---------------------------- |
| Python         | Programming Language         |
| OpenCV         | Face Detection & Recognition |
| NumPy          | Numerical Operations         |
| Pillow         | Image Processing             |
| Haar Cascade   | Face Detection               |
| LBPH Algorithm | Face Recognition             |

---

## 📁 Project Structure

```text
Face_Recognition_System/
│
├── dataset/
│   ├── Person1/
│   ├── Person2/
│   └── ...
│
├── trainer/
│   ├── trainer.yml
│   └── labels.txt
│
├── collect_faces.py
├── train_model.py
├── recognize.py
├── haarcascade_frontalface_default.xml
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Face_Recognition_System.git
cd Face_Recognition_System
```

### 2️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv .venv
```

Activate it:

**Windows**

```bash
.venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Use

### Step 1 — Collect Face Images

```bash
python collect_faces.py
```

Enter the person's name and capture approximately 100 face images.

---

### Step 2 — Train the Model

```bash
python train_model.py
```

This creates:

* `trainer.yml`
* `labels.txt`

---

### Step 3 — Start Face Recognition

```bash
python recognize.py
```

The webcam will start and recognize registered users in real time.

---

## 🧠 Working Flow

```text
Start
   │
   ▼
Capture Face Images
   │
   ▼
Store Images in Dataset
   │
   ▼
Train LBPH Model
   │
   ▼
Save Trained Model
   │
   ▼
Start Webcam
   │
   ▼
Detect Face
   │
   ▼
Recognize Face
   │
   ├──────────────► Known Person ✔
   │
   └──────────────► Unknown Person ❌
```

---

## 📚 Libraries Used

```text
opencv-contrib-python
numpy
Pillow
```

Install them using:

```bash
pip install -r requirements.txt
```

---

## 💡 Future Enhancements

* 📋 Automatic Attendance System
* 📄 CSV/Excel Attendance Reports
* 🖥️ Modern GUI (Tkinter/CustomTkinter)
* ☁️ Cloud Database Integration
* 📱 Mobile Camera Support
* 🌙 Low-Light Face Detection
* 🔐 User Authentication
* 📊 Attendance Analytics Dashboard
* 😊 Face Mask Detection
* 😀 Emotion Recognition

---

## 📷 Output

* Detects faces from a live webcam feed.
* Displays the registered person's name.
* Marks unknown faces as **Unknown**.
* Supports recognition of multiple registered users.

---

## 🎯 Learning Outcomes

Through this project, you will understand:

* Computer Vision fundamentals
* Face Detection using Haar Cascade
* Face Recognition using LBPH
* Image preprocessing
* OpenCV basics
* Real-time webcam processing
* Dataset creation and model training

---

## 🤝 Contributing

Contributions, suggestions, and improvements are always welcome.

1. Fork the repository.
2. Create a new branch.
3. Commit your changes.
4. Push to your fork.
5. Open a Pull Request.

---

## 📄 License

This project is licensed under the **MIT License**.

---

## 👨‍💻 Author

**Ashish Saini**

**B.Sc. Artificial Intelligence & Machine Learning**

Passionate about Artificial Intelligence, Machine Learning, Computer Vision, and Data Science.

If you found this project helpful, don't forget to ⭐ **star the repository** and share your feedback!

---

> **"Transforming pixels into intelligence through the power of AI and Computer Vision."** 🚀
