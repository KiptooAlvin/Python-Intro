import nbformat as nbf
from pathlib import Path

nb = nbf.v4.new_notebook()

# --- MARKDOWN: Title ---
nb.cells.append(nbf.v4.new_markdown_cell("""# 🏝️ Tanzania Tourism Prediction Challenge
### Zindi Challenge – Preprocessing, Feature Engineering, and Modeling

**Goal:** Predict `total_cost` (tourist expenditure) using preprocessing and machine-learning techniques.

---

### Steps
1. Data exploration  
2. Handle missing data & outliers  
3. Encode categorical variables  
4. Feature engineering  
5. Train & compare five models  
6. Prepare submission

---
"""))

# --- IMPORTS ---
nb.cells.append(nbf.v4.new_code_cell("""# Step 1: Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor

import warnings
warnings.filterwarnings('ignore')

pd.set_option('display.max_columns', None)
"""))

# --- LOAD DATA ---
nb.cells.append(nbf.v4.new_code_cell("""# Step 2: Load Data
train = pd.read_csv('/content/Train.csv')
test = pd.read_csv('/content/Test.csv')
sample_submission = pd.read_csv('/content/SampleSubmission.csv')

train.shape, test.shape
"""))

nb.cells.append(nbf.v4.new_code_cell("train.head()"))
nb.cells.append(nbf.v4.new_code_cell("train.info()\ntrain.describe(include='all').T.head(10)"))

# --- MISSING VALUES ---
nb.cells.append(nbf.v4.new_markdown_cell("## Step 3: Handle Missing Values and Outliers"))
nb.cells.append(nbf.v4.new_code_cell("""# Fill missing values
for col in train.select_dtypes(include='number').columns:
    train[col].fillna(train[col].median(), inplace=True)

for col in train.select_dtypes(include='object').columns:
    train[col].fillna(train[col].mode()[0], inplace=True)
"""))

nb.cells.append(nbf.v4.new_code_cell("""# Remove outliers in 'total_cost'
Q1 = train['total_cost'].quantile(0.25)
Q3 = train['total_cost'].quantile(0.75)
IQR = Q3 - Q1
lower, upper = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR
train = train[(train['total_cost'] >= lower) & (train['total_cost'] <= upper)]
print("After outlier removal:", train.shape)
"""))

# --- ENCODING ---
nb.cells.append(nbf.v4.new_markdown_cell("## Step 4: Encode Categorical Variables"))
nb.cells.append(nbf.v4.new_code_cell("""le = LabelEncoder()
binary_cols = [col for col in train.columns if train[col].nunique() == 2]
for col in binary_cols:
    train[col] = le.fit_transform(train[col])
    if col in test.columns:
        test[col] = le.transform(test[col])

multi_cat_cols = [col for col in train.select_dtypes(include='object').columns if train[col].nunique() > 2]
train = pd.get_dummies(train, columns=multi_cat_cols, drop_first=True)
test = pd.get_dummies(test, columns=multi_cat_cols, drop_first=True)

# Align columns between train and test
train, test = train.align(test, join='left', axis=1, fill_value=0)
"""))

# --- FEATURE ENGINEERING ---
nb.cells.append(nbf.v4.new_markdown_cell("## Step 5: Feature Engineering"))
nb.cells.append(nbf.v4.new_code_cell("""train['total_nights'] = train['night_mainland'] + train['night_zanzibar']
test['total_nights'] = test['night_mainland'] + test['night_zanzibar']

train['cost_per_night'] = train['total_cost'] / (train['total_nights'] + 1)
train['cost_per_night'] = train['cost_per_night'].replace([np.inf, -np.inf], np.nan).fillna(0)

train['mainland_ratio'] = train['night_mainland'] / (train['total_nights'] + 1)
test['mainland_ratio'] = test['night_mainland'] / (test['total_nights'] + 1)
"""))

# --- MODELING ---
nb.cells.append(nbf.v4.new_markdown_cell("## Step 6: Modeling and Evaluation — 5 Models"))
nb.cells.append(nbf.v4.new_code_cell("""# Prepare features
X = train.drop(columns=['total_cost'])
y = train['total_cost']

X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)

# Define models
models = {
    "Linear Regression": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(random_state=42),
    "Random Forest": RandomForestRegressor(random_state=42, n_estimators=100),
    "Gradient Boosting": GradientBoostingRegressor(random_state=42),
}

# Train and evaluate
mae_scores = {}
for name, model in models.items():
    model.fit(X_train, y_train)
    preds = model.predict(X_val)
    mae = mean_absolute_error(y_val, preds)
    mae_scores[name] = mae
    print(f"{name} MAE: {mae:.2f}")
"""))

# --- XGBOOST ---
nb.cells.append(nbf.v4.new_code_cell("""# Install and use XGBoost
!pip install xgboost -q
from xgboost import XGBRegressor

xgb = XGBRegressor(random_state=42, n_estimators=300, learning_rate=0.1)
xgb.fit(X_train, y_train)
xgb_preds = xgb.predict(X_val)

mae_xgb = mean_absolute_error(y_val, xgb_preds)
print(f"XGBoost MAE: {mae_xgb:.2f}")

mae_scores["XGBoost"] = mae_xgb
"""))

nb.cells.append(nbf.v4.new_code_cell("""# Compare MAE scores
mae_df = pd.DataFrame(list(mae_scores.items()), columns=['Model', 'MAE']).sort_values('MAE')
mae_df
"""))

# --- BEST MODEL ---
nb.cells.append(nbf.v4.new_code_cell("""best_model_name = mae_df.iloc[0]['Model']
print(f"Best Model: {best_model_name}")

if best_model_name == 'Linear Regression':
    best_model = models['Linear Regression']
elif best_model_name == 'Decision Tree':
    best_model = models['Decision Tree']
elif best_model_name == 'Random Forest':
    best_model = models['Random Forest']
elif best_model_name == 'Gradient Boosting':
    best_model = models['Gradient Boosting']
else:
    best_model = xgb

best_model.fit(X, y)
test_preds = best_model.predict(test)
"""))

# --- SUBMISSION ---
nb.cells.append(nbf.v4.new_markdown_cell("## Step 7: Prepare Submission"))
nb.cells.append(nbf.v4.new_code_cell("""submission = pd.DataFrame({
    'test_id': test['ID'] if 'ID' in test.columns else sample_submission['test_id'],
    'total_cost': test_preds
})

submission.to_csv('submission.csv', index=False)
submission.head()
"""))

# Save notebook
output_path = Path("D:/Python/Tanzania_Tourism_Prediction.ipynb")
nbf.write(nb, output_path)
output_path
