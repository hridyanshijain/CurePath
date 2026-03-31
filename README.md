#🩺 CurePath
Intelligent Medicine Recommendation & Personalized Health Assistant

CurePath is an AI-powered healthcare recommendation system designed to assist users in identifying potential diseases based on symptoms and receiving personalized medicine suggestions, diet plans, workout routines, and chatbot-based guidance.
The system integrates machine learning, data-driven recommendations, and a conversational chatbot to deliver a holistic health-support experience.

🚀 Features
🔍 Disease Prediction
Predicts possible diseases based on user-input symptoms
Uses a trained machine learning classification model
Multi-label symptom handling for accurate predictions
💊 Personalized Medicine Recommendation
Recommends medicines based on predicted disease
Includes:
Medicine name
Dosage information
Usage instructions
Precautionary notes
Designed for informational support only, not a substitute for a doctor
🥗 Personalized Diet Plan
Disease-specific diet recommendations
Categorized into:
Foods to Eat
Foods to Avoid
Helps improve recovery and overall wellness
🏋️ Personalized Workout Plan
Customized workout suggestions based on health condition
Focuses on:
Safe exercises
Activity intensity guidance
Lifestyle improvement
🤖 Healthcare Chatbot
Interactive chatbot for:
Disease-related queries
Medicine guidance
Diet and workout tips
Provides instant, user-friendly responses
Enhances user engagement and accessibility
🌐 Web Application
Built using Flask
Clean and responsive UI
Step-by-step symptom selection
Displays results in a structured and user-friendly format
🧠 Technology Stack
Machine Learning
Python
Scikit-learn
Multi-label classification
Pickle for model serialization
Backend
Flask (Python)
Pandas & NumPy for data processing
Frontend
HTML5
CSS3
Bootstrap
Jinja2 templating
Data
Symptom–Disease Dataset
Medicine Recommendation Dataset
Diet & Workout Recommendation Dataset
📂 Project Structure
CurePath/
│
├── app.py                     # Main Flask application
├── model/
│   └── disease_model.pkl      # Trained ML model
│
├── data/
│   ├── enhanced_dataset.csv   # Symptom-disease dataset
│   ├── full_medicine_dataset.csv
│   ├── diet_dataset.csv
│   └── workout_dataset.csv
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── result.html
│
├── static/
│   ├── css/
│   └── images/
│
├── chatbot/
│   └── chatbot_logic.py
│
├── requirements.txt
└── README.md
⚙️ How It Works
User selects symptoms via the web interface
Symptoms are encoded and passed to the ML model
Model predicts the most probable disease
System fetches:
Recommended medicines
Personalized diet plan
Suitable workout routine
Chatbot assists users with additional health queries
🧪 Model Training Overview
Symptom data is preprocessed and binarized
Multi-label classification model is trained
Model is saved using pickle
Loaded dynamically during runtime for predictions
🖥️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/your-username/CurePath.git
cd CurePath
2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # Windows
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Run the Application
python app.py
5️⃣ Open in Browser
http://127.0.0.1:5000/
⚠️ Disclaimer

CurePath is an educational and informational system only.
It does NOT replace professional medical consultation.
Always consult a certified healthcare provider before taking any medication or following a treatment plan.

🌟 Future Enhancements
User authentication and profile-based personalization
Real-time chatbot using NLP models
Severity-based disease ranking
Doctor recommendation system
Mobile application integration
Cloud deployment
👩‍💻 Author

CurePath
Developed as a Machine Learning & Healthcare Recommendation Project
Designed for academic and learning purposes.
