# Basic ML pipeline with feature engineering
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

data = pd.read_csv('customer_data.csv')

def transform_for_ml(data):
    df = pd.get_dummies(df, columns=['category', 'region'])
    df['days_since_last_puurchases'] = (pd.Timestamp.now()- pd.to_datetime(df['last_purchase_date'])).dt.days
    df['is_recent_customer'] = (df['days_since_last_purchase'] < 30).astype(int)
    df = df.drop(['customer_id', 'last_purchase_date'], axis=1)
    return df

transformed_data = transform_for_ml(data)


X = transformed_data.drop('will_churn', axis = 1)
y = transformed_data['will_churn']

X_train, X_test, y_train, Y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = RandomForestClassifier()
model.fit(X_train_scaled, y_train)

predictions = model.predict(X_test_scaled)
accuracy = accuracy_score(Y_test, predictions)

print(f"Model Accuracy: {accuracy:.2f}")

import joblib

joblib.dump(model, 'churn_model.joblib')
joblib.dump(scaler, 'scaler.joblib')
joblib.dump(transform_for_ml, 'transform_function.joblib')