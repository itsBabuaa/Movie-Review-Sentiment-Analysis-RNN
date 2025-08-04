# 🎬 Movie Review Sentiment Analyzer

An advanced deep learning-powered web application that predicts the sentiment of movie reviews using a Simple Recurrent Neural Network (SimpleRNN).

✅ Sentiment Classification ✅ Trained on IMDB Dataset ✅ Built with TensorFlow and Streamlit

Built with Python and Streamlit, the app allows users to input any movie review and get instant feedback on whether it's positive or negative.

---

## 🚀 Features

- Predicts sentiment: **Positive** or **Negative**
- User-friendly interface with:
  - Text input box for entering movie reviews
  - Submit button for real-time predictions
  - Warning message if input is empty
- Real-time feedback using trained deep learning model

---

## 🧠 Model Details

- **Algorithm**: Simple Recurrent Neural Network (SimpleRNN)
- **Embedding Layer**: Converts words into dense vectors
- **Framework**: TensorFlow & Keras
- **Dataset**: IMDB Movie Review Dataset
- **Accuracy**: Achieved **97.76%**
- **Training Highlights**:
  - Text tokenization and sequence padding
  - SimpleRNN layer for processing review sequences
  - Dense layer with sigmoid activation for binary classification
  - Used EarlyStopping to prevent overfitting


## 🛠️ Tech Stack

- Python 3.11
- NumPy, Pandas
- TensorFlow, Keras
- scikit-learn
- Streamlit for frontend UI

## 🔧 How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/itsBabuaa/Movie-Review-Sentiment-Analysis-RNN.git
   cd Movie-Review-Sentiment-Analysis-RNN
    ```

2. **Create a virtual environment:**

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Launch the Streamlit app:**

   ```bash
   streamlit run app.py
   ```


## 🙏 Acknowledgments

Thanks to open-source contributors for tools like TensorFlow, Keras, and Streamlit that made this project possible.

## 👨‍💻 Developed by [@itsBabuaa](https://github.com/itsBabuaa)

⭐ If you found this project helpful, consider giving it a star!
