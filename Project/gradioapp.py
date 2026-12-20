import pickle
import numpy as np
import pandas as pd
import gradio as gr

transaction_types = ["CASH_IN", "CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER"]

# Load the trained model saved by fraud_detection.py
with open("fraud_model.sav", "rb") as model_file:
    fraud_model = pickle.load(model_file)


def predict_fraud(step, transaction_type, amount, sender_old_balance,
                  sender_new_balance, receiver_old_balance,
                  receiver_new_balance):
    """Return the prediction and the fraud probability for one transaction."""
    money_values = [amount, sender_old_balance, sender_new_balance,
                    receiver_old_balance, receiver_new_balance]
    for value in money_values:
        if value is None or value < 0:
            return "Please enter 0 or more in every money box", ""

    # Same columns, names and order as the training features
    features = pd.DataFrame({
        "step": [step],
        "amount": [np.log1p(amount)],
        "oldbalanceOrg": [np.log1p(sender_old_balance)],
        "newbalanceOrig": [np.log1p(sender_new_balance)],
        "oldbalanceDest": [np.log1p(receiver_old_balance)],
        "newbalanceDest": [np.log1p(receiver_new_balance)]})
    for type_name in transaction_types:
        features["type_" + type_name] = int(transaction_type == type_name)

    prediction = fraud_model.predict(features)[0]
    fraud_probability = fraud_model.predict_proba(features)[0][1]
    probability_text = str(round(fraud_probability * 100, 2)) + " %"

    if prediction == 1:
        return "Fraud", probability_text
    return "Not fraud", probability_text


app = gr.Interface(
    fn=predict_fraud,
    inputs=[gr.Number(label="Step (hour)", value=1),
            gr.Dropdown(transaction_types, label="Transaction type",
                        value="TRANSFER"),
            gr.Number(label="Amount", value=5000),
            gr.Number(label="Sender old balance", value=5000),
            gr.Number(label="Sender new balance", value=0),
            gr.Number(label="Receiver old balance", value=0),
            gr.Number(label="Receiver new balance", value=0)],
    outputs=[gr.Textbox(label="Prediction"),
             gr.Textbox(label="Fraud probability")],
    title="Financial Fraud Detection",
    description="Enter the details of a transaction to check if it is fraud.")

app.launch()
