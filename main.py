import streamlit as st
import tensorflow as tf
import numpy as np
import time
from plant_info import disease_info
class_names = ['Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust', 'Apple___healthy',
                    'Blueberry___healthy', 'Cherry_(including_sour)___Powdery_mildew', 
                    'Cherry_(including_sour)___healthy', 'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot', 
                    'Corn_(maize)___Common_rust_', 'Corn_(maize)___Northern_Leaf_Blight', 'Corn_(maize)___healthy', 
                    'Grape___Black_rot', 'Grape___Esca_(Black_Measles)', 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)', 
                    'Grape___healthy', 'Orange___Haunglongbing_(Citrus_greening)', 'Peach___Bacterial_spot',
                    'Peach___healthy', 'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy', 
                    'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy', 
                    'Raspberry___healthy', 'Soybean___healthy', 'Squash___Powdery_mildew', 
                    'Strawberry___Leaf_scorch', 'Strawberry___healthy', 'Tomato___Bacterial_spot', 
                    'Tomato___Early_blight', 'Tomato___Late_blight', 'Tomato___Leaf_Mold', 
                    'Tomato___Septoria_leaf_spot', 'Tomato___Spider_mites Two-spotted_spider_mite', 
                    'Tomato___Target_Spot', 'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Tomato_mosaic_virus',
                      'Tomato___healthy']
#additional settings
st.set_page_config(
    page_title="🌿 AI Plant Disease Recognition",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)
#additional settings
st.markdown("""
<style>

.main{
background-color:#F6FFF5;
}

h1{
color:#2E8B57;
}

h2{
color:#2E8B57;
}

.stButton>button{
background:#2E8B57;
color:white;
font-size:18px;
border-radius:10px;
height:50px;
width:220px;
}

.stButton>button:hover{
background:#1b5e20;
color:white;
}

</style>
""",unsafe_allow_html=True)

#tensorflow model prediction
def model_predict(test_image):
    model=tf.keras.models.load_model('trained_model.keras')
    image = tf.keras.preprocessing.image.load_img(
    test_image,
    target_size=(128, 128)
)

    input_arr = tf.keras.preprocessing.image.img_to_array(image)
    input_arr=np.array([input_arr])
    prediction=model.predict(input_arr)
    result_index=np.argmax(prediction)
    return result_index
#sidebar
# st.sidebar.title("Dashboard")
# additional settings
st.sidebar.image("logo.png",width=150)

st.sidebar.title("🌿 Plant AI")

st.sidebar.markdown("""
### Deep Learning Based

Plant Disease Detection

Version 1.0
""")
app_mode = st.sidebar.selectbox("Choose the app mode", ["Home","About","Disease Recognition"])

#Home page
if app_mode=="Home":
    # additional settings
    # st.header("Plant Disease Recognition System")
    st.title("🌿 AI Powered Plant Disease Detection")

    st.subheader("Detect Plant Diseases in Seconds")
    image_path="home_page_image.jpeg"
    # st.image(image_path, width="content")
    # st.image(image_path, width=300)
    # additional settings
    col1,col2,col3,col4=st.columns(4)

    col1.metric("Diseases","38")
    col2.metric("Training Images","70,295")
    col3.metric("Validation Images","17,572")
    col4.metric("Accuracy","99.21%")
    st.markdown("""
                Welcome to the Plant Disease Recognition System! 🌿🔍
    
    Our mission is to help in identifying plant diseases efficiently. Upload an image of a plant, and our system will analyze it to detect any signs of diseases. Together, let's protect our crops and ensure a healthier harvest!

    ### How It Works
    1. **Upload Image:** Go to the **Disease Recognition** page and upload an image of a plant with suspected diseases.
    2. **Analysis:** Our system will process the image using advanced algorithms to identify potential diseases.
    3. **Results:** View the results and recommendations for further action.

    ### Why Choose Us?
    - **Accuracy:** Our system utilizes state-of-the-art machine learning techniques for accurate disease detection.
    - **User-Friendly:** Simple and intuitive interface for seamless user experience.
    - **Fast and Efficient:** Receive results in seconds, allowing for quick decision-making.

    ### Get Started
    Click on the **Disease Recognition** page in the sidebar to upload an image and experience the power of our Plant Disease Recognition System!

    ### About Us
    Learn more about the project, on the **About** page.
    """)
    #About page
elif app_mode=="About":
    # st.header("About the Project")
    st.title("About the Project")
    st.markdown("""
                #### About Dataset
                This dataset is recreated using offline augmentation from the original dataset.The original dataset can be found on this github repo.
                This dataset consists of about 87K rgb images of healthy and diseased crop leaves which is categorized into 38 different classes.The total dataset is divided into 80/20 ratio of training and validation set preserving the directory structure.
                A new directory containing 33 test images is created later for prediction purpose.
                #### Content
                1. train (70295 images)
                2. test (33 images)
                3. validation (17572 images)
                #### Future Work
                1. The model can be improved by using more data and training for more epochs.
                2. The model can be improved by using more complex architectures like ResNet, Inception, etc.
                3. The model can be improved by using more data augmentation techniques.
                4. The model can be improved by using more advanced techniques like transfer learning, ensemble learning, etc.
                
    """)
    #Prediction Page
elif(app_mode=="Disease Recognition"):
    # st.header("Disease Recognition")
    st.title("Disease Recognition")
    test_image = st.file_uploader(
    "Choose an Image",
    type=["jpg", "jpeg", "png"]
)

    if st.button("Show Image"):
        if test_image is not None:
            st.image(test_image, width="stretch")
        else:
            st.warning("Please upload an image first.")
    #Predict button
    if(st.button("Predict")):
        with st.spinner('Wait for it...'):
            # st.snow()
            st.write("Prediction Result")
            result_index = model_predict(test_image)
            predicted_disease=class_names[result_index]
            st.write("Predicted Disease: ",predicted_disease)
            st.write("Dictionary contains:", predicted_disease in disease_info)
            # additional settings
            prediction_model=tf.keras.models.load_model("trained_model.keras")
            


            image=tf.keras.preprocessing.image.load_img(
            test_image,
            target_size=(128,128)
        
            )

            input_arr=tf.keras.preprocessing.image.img_to_array(image)

            input_arr=np.array([input_arr])

            prediction=prediction_model.predict(input_arr)

            confidence=float(np.max(prediction))
            #Reading Labels..........
            # class_names = ['Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust', 'Apple___healthy',
                    # 'Blueberry___healthy', 'Cherry_(including_sour)___Powdery_mildew', 
                    # 'Cherry_(including_sour)___healthy', 'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot', 
                    # 'Corn_(maize)___Common_rust_', 'Corn_(maize)___Northern_Leaf_Blight', 'Corn_(maize)___healthy', 
                    # 'Grape___Black_rot', 'Grape___Esca_(Black_Measles)', 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)', 
                    # 'Grape___healthy', 'Orange___Haunglongbing_(Citrus_greening)', 'Peach___Bacterial_spot',
                    # 'Peach___healthy', 'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy', 
                    # 'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy', 
                    # 'Raspberry___healthy', 'Soybean___healthy', 'Squash___Powdery_mildew', 
                    # 'Strawberry___Leaf_scorch', 'Strawberry___healthy', 'Tomato___Bacterial_spot', 
                    # 'Tomato___Early_blight', 'Tomato___Late_blight', 'Tomato___Leaf_Mold', 
                    # 'Tomato___Septoria_leaf_spot', 'Tomato___Spider_mites Two-spotted_spider_mite', 
                    # 'Tomato___Target_Spot', 'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Tomato_mosaic_virus',
                    #   'Tomato___healthy']
        # st.success("Model is Predicting it's a {}".format(class_names[result_index]))
        # additional settings
        st.success(f"Prediction : {class_names[result_index]}")

        disease = class_names[result_index]

        if disease in disease_info:

            info = disease_info[disease]

            st.markdown("---")

            st.subheader("🦠 Disease")
            st.success(disease.replace("___"," : "))

            if  "Cause" in info:
                st.subheader("🧬 Cause")
                st.info(info["Cause"])

            if "Symptoms" in info:
                st.subheader("🍂 Symptoms")
            for item in info["Symptoms"]:
                st.write("•", item)

            if "Treatment" in info:
                st.subheader("💊 Treatment")
            for item in info["Treatment"]:
                st.write("✅", item)

            if "Organic" in info:
                st.subheader("🌿 Organic Treatment")
            for item in info["Organic"]:
                st.write("🌱", item)

            if "Fertilizer" in info:
                st.subheader("🌾 Fertilizer")
            for item in info["Fertilizer"]:
                st.write("🧪", item)

            if "Prevention" in info:
                st.subheader("🛡 Prevention")
            for item in info["Prevention"]:
                st.write("✔", item)

            confidence = prediction[0][result_index] * 100

            st.metric("Prediction Confidence", f"{confidence:.2f}%")

        else:

            st.warning("Information not available for this disease.")
            st.info("Prediction completed successfully.")
        
# Step 1: Open the Project
# Open Visual Studio Code.
# Go to:
# File → Open Folder
# Select your project folder:
# Downloads
#     └── plant
#          └── New Plant Diseases Dataset(Augmented)
# Step 2: Open Terminal
# In VS Code
# Terminal
# New Terminal
# or
# Ctrl + `
#  Step 3: Activate Virtual Environment
# Your virtual environment is located at
# C:\Users\Sweta kumari\tf_env
# In PowerShell run of vs code terminal
# C:\Users\Sweta kumari\tf_env\Scripts\Activate.ps1
# If using CMD
# C:\Users\Sweta kumari\tf_env\Scripts\activate.bat
# If activated successfully you will see
# (tf_env)
# before the terminal path.
# Example
# (tf_env) PS C:\Users\Sweta kumari\Downloads\plant\New Plant Diseases Dataset(Augmented)>
# Step 4: Move to Project Folder
# If you are not already inside the project folder
# cd "C:\Users\Sweta kumari\Downloads\plant\New Plant Diseases Dataset(Augmented)"
# Check files
# dir
# You should see
# main.py
# trained_model_final.keras
# train
# valid
# test
# ____________________________________________________________________________________________________________________________________
# Step 5: Install Packages (Only First Time)
# If packages are missing
# pip install tensorflow
# pip install streamlit
# pip install opencv-python
# pip install pillow
# pip install numpy
# pip install matplotlib
# pip install seaborn
# pip install scikit-learn
# Step 6: Check Installed Packages
# pip list
# You should see
# tensorflow
# streamlit
# opencv-python
# numpy
# pillow
# scikit-learn
# _____________________________________________________________________________________________________________________________________
# Step 7: Run Streamlit
# Inside the project folder
# streamlit run main.py
# Browser opens automatically
# http://localhost:8501
# _____________________________________________________________________________________________________________________________________
# Step 8: If Browser Doesn't Open
# Open browser
# Visit
# http://localhost:8501
# _______________________________________________________________________________________________________________________________________
# Step 9: Upload Image
# Choose
# Disease Recognition
# Upload
# jpg
# jpeg
# png
# Click
# Predict
# ______________________________________________________________________________________________________________________________________
#  Step 10: Stop Streamlit
# Press
# Ctrl + C
# ______________________________________________________________________________________________________________________________________
# Step 11: Close Environment
# Simply close VS Code
# or type
# deactivate
# _______________________________________________________________________________________________________________________________________
# 📂 Project Structure
# Plant Disease Detection
# │
# ├── main.py
# ├── trained_model_final.keras
# ├── training_hist.json
# │
# ├── train
# ├── valid
# ├── test
# │
# ├── images
# ├── css
# ├── assets
# │
# └── README.md
# ______________________________________________________________________________________________________________________________________
# If TensorFlow Gives Error
# Activate environment
# C:\Users\Sweta kumari\tf_env\Scripts\Activate.ps1
# Then check
# python
# Inside Python
# import tensorflow as tf
# print(tf.__version__)
# Expected
# 2.21.0
# Exit
# exit()
# 📂 If Streamlit is Not Found
# pip install streamlit
# 📂 If OpenCV Error
# pip install opencv-python
# 📂 If Scikit-Learn Error
# pip install scikit-learn
# 📂 If Pillow Error
# pip install pillow
# 📂 Run Everything From Scratch
# C:\Users\Sweta kumari\tf_env\Scripts\Activate.ps1
# cd "C:\Users\Sweta kumari\Downloads\plant\New Plant Diseases Dataset(Augmented)"
# streamlit run main.py
# 📂 Before Closing the Project
# Always save

# Ctrl + S

# Save your trained model if you retrain it:

# model.save("trained_model_final.keras")
# 📂 Backup Your Project

# Keep these files safe:

# main.py
# trained_model_final.keras
# training_hist.json
# train/
# valid/
# test/


    