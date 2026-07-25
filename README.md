# Plant Disease Detection using Deep Learning

An AI-powered web application that identifies plant diseases from leaf images using a Convolutional Neural Network (CNN). The application provides disease diagnosis along with causes, symptoms, treatment recommendations, fertilizer suggestions, organic remedies, and prevention methods.

> **Current Status:** The model performs very well on images similar to the PlantVillage dataset. I am currently working on improving its performance for real-world field images captured using mobile phones.

---

##  Features

-  Detects **38 different plant diseases and healthy leaves**
-  CNN-based Deep Learning model built using TensorFlow/Keras
-  Upload a leaf image for prediction
-  Displays prediction confidence score
-  Provides disease treatment recommendations
-  Suggests organic treatment methods
-  Recommends fertilizers
-  Shows prevention tips
-  Interactive web interface built with Streamlit

---

## 🛠 Tech Stack

- Python
- TensorFlow / Keras
- NumPy
- OpenCV
- Streamlit
- Matplotlib
- Scikit-learn

---

##  Dataset

**Dataset:** PlantVillage Dataset

- Total Classes: **38**
- Includes healthy and diseased leaves
- Images are preprocessed and resized before training
- link-(https://www.kaggle.com/datasets/mgmitesh/plant-disease-detection-dataset)
  

---

##  Model Architecture

The CNN model consists of:

- Data Augmentation
- Convolution Layers
- Batch Normalization
- MaxPooling Layers
- Dropout
- Fully Connected Dense Layers
- Softmax Output Layer

Optimizer:
- Adam

Loss Function:
- Categorical Crossentropy

Evaluation Metric:
- Accuracy

---

## Model Performance

| Metric | Value |
|---------|---------|
| Training Accuracy | **99.63%** |
| Validation Accuracy | **99.21%** |
| Validation Loss | **0.0252** |

Classification Report:

- Precision: **99%**
- Recall: **99%**
- F1-Score: **99%**

---

##  Application Screenshots

### Home Page

### Disease Prediction

### Disease Information

##  Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Plant-Disease-Detection.git
```

Move into project folder

```bash
cd Plant-Disease-Detection
```

Create virtual environment

```bash
python -m venv tf_env
```

Activate environment

Windows

```bash
tf_env\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run Streamlit

```bash
streamlit run main.py
```

---

## 📁 Project Structure

```
Plant-Disease-Detection/
│
├── main.py
├── trained_model.keras
├── plant_info.py
├── requirements.txt
├── README.md
├── Training.ipynb
├── dataset/
├── screenshots/
└── assets/
```

---

##  Future Improvements

I am actively working on the following improvements:

- Improve prediction accuracy for real-world field images
- Automatic leaf detection using YOLO/OpenCV
- Support multiple leaves in a single image
- Weather-based disease risk prediction
- Top-3 prediction probabilities
- Grad-CAM visualization
- Mobile-friendly deployment
- Disease severity estimation
- Multi-language support

---

##  Current Limitation

The model is trained on the **PlantVillage Dataset**, which mainly contains images captured under controlled conditions with clean backgrounds.

As a result:

- It performs exceptionally well on PlantVillage-like images.
- Some real-world field images with complex backgrounds, poor lighting, multiple leaves, or different camera angles may not be classified correctly.

I am currently working on improving the model by training it on real-world agricultural datasets and incorporating automatic leaf segmentation before prediction.

---

## Learning Outcomes

Through this project I gained practical experience in:

- Deep Learning using CNN
- Image Classification
- TensorFlow/Keras
- Model Training & Evaluation
- Streamlit Deployment
- Data Augmentation
- Git & GitHub
- Python Application Development

---

##  Author

**Sweta Kumari**

B.Tech Information Technology

Interested in:

- Artificial Intelligence
- Machine Learning
- Deep Learning
- Python Development



## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
