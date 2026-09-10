# 🌿 PlantGuard AI
### Deep Learning Based Plant Disease Detection

PlantGuard AI is a deep learning-based web application that detects plant diseases from leaf images using a Convolutional Neural Network (CNN).

The application supports **38 plant disease and healthy-leaf classes** and provides prediction results along with disease information, symptoms, causes, treatment recommendations, fertilizer suggestions, organic remedies, and prevention tips.

---

## 🚀 Features

- 🌱 Detects **38 plant disease and healthy-leaf classes**
- 🧠 CNN-based image classification using TensorFlow/Keras
- 📷 Upload a plant leaf image for prediction
- 📊 Displays prediction confidence
- 🔝 Provides top prediction results
- 💊 Shows disease treatment recommendations
- 🌿 Provides organic treatment suggestions
- 🧪 Provides fertilizer recommendations
- 🛡️ Shows disease prevention methods
- 🖥️ Interactive web interface built with Streamlit
- ⚠️ Includes prediction limitations and confidence-aware handling

---

## 🛠️ Tech Stack

### Programming Language
- Python

### Machine Learning / Deep Learning
- TensorFlow
- Keras
- Convolutional Neural Networks (CNN)

### Computer Vision
- OpenCV
- NumPy

### Data Analysis & Evaluation
- Pandas
- Matplotlib
- Scikit-learn

### Web Application
- Streamlit

### Development Tools
- Jupyter Notebook
- Git
- GitHub

---

## 📊 Dataset

### PlantVillage Dataset

The model was trained using the PlantVillage-based plant disease dataset.

**Dataset information:**

- Number of classes: **38**
- Contains healthy and diseased plant leaf images
- Images are resized to **128 × 128 pixels**
- Images are organized into training and validation datasets

Dataset source:

https://www.kaggle.com/datasets/mgmitesh/plant-disease-detection-dataset

---

## 🧠 Model Architecture

PlantGuard AI uses a custom **Convolutional Neural Network (CNN)** for multi-class plant disease classification.

The architecture includes:

- Convolutional layers
- Batch Normalization
- MaxPooling layers
- Fully connected Dense layers
- Dropout regularization
- Softmax output layer

### Training Configuration

| Parameter | Value |
|---|---|
| Input Image Size | 128 × 128 × 3 |
| Number of Classes | 38 |
| Optimizer | Adam |
| Learning Rate | 0.0001 |
| Loss Function | Categorical Crossentropy |
| Output Activation | Softmax |
| Batch Size | 32 |

---

## 📈 Model Performance

The model achieved the following results on the validation dataset:

| Metric | Result |
|---|---:|
| Training Accuracy | **99.63%** |
| Validation Accuracy | **99.21%** |
| Validation Loss | **0.0252** |
| Precision | **~99%** |
| Recall | **~99%** |
| F1-Score | **~99%** |

> **Important:** These results represent performance on the validation data from the same general dataset distribution used for training. They should not be interpreted as equivalent to real-world field accuracy.

---

## 🖥️ Application

PlantGuard AI provides a Streamlit-based interface where users can upload a plant leaf image and receive a predicted class.

The application provides:

1. Image upload
2. Image preview
3. Disease/healthy prediction
4. Prediction confidence
5. Top prediction results
6. Disease information
7. Symptoms and causes
8. Treatment recommendations
9. Fertilizer suggestions
10. Organic remedies
11. Prevention methods

---

