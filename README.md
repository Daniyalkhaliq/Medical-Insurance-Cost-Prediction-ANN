\# Medical Insurance Cost Prediction Using ANN



\## Project Overview

This project uses an Artificial Neural Network (ANN) to predict medical insurance costs based on personal information.



The trained ANN model is deployed using Flask, allowing users to enter their details through a web interface and receive predicted insurance charges.



\## Dataset

Medical Cost Personal Dataset from Kaggle.



Dataset features:

\- Age

\- Gender

\- BMI

\- Number of Children

\- Smoking Status

\- Region



Target variable: Insurance Charges



\## Technologies Used

\- Python

\- TensorFlow

\- Keras

\- Flask

\- Pandas

\- Scikit-learn

\- HTML and CSS



\## Model Information

The ANN model was trained using:

\- ReLU activation function

\- Adam optimizer

\- Mean Squared Error loss function

\- 64 and 32 hidden-layer neurons



\## Project Files

\- app.py: Flask application

\- ann\_model.keras: Trained ANN model

\- scaler.pkl: Saved preprocessing scaler

\- feature\_columns.pkl: Saved feature columns

\- templates/index.html: Web interface

\- requirements.txt: Required Python libraries



\## How to Run

1\. Install the required libraries using:

&#x20;  pip install -r requirements.txt



2\. Run the Flask application:

&#x20;  python app.py



3\. Open the following address in your browser:

&#x20;  http://127.0.0.1:5000



\## Conclusion

The project successfully integrates an Artificial Neural Network with Flask to provide medical insurance cost predictions through a simple web application.

