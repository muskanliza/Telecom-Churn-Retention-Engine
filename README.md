# Telecom Customer Churn & Retention Engine

**Applied Data Mining & End-to-End AI Deployment: From Raw Data Hygiene to a Live Public Web App**
Track A: Telecom Customer Churn (binary classification)

**Live app:** <https://telecom-churn-retention-engine-fpczjnpjhw6docoj7h2vud.streamlit.app/>

**Repository:** <https://github.com/muskanliza/Telecom-Churn-Retention-Engine>

## 1. Project overview
An end-to-end data mining project: raw customer data is cleaned and analysed, four classifiers are
compared, the best one is tuned and saved with its preprocessing, and a Streamlit app
(**Telecom Churn Risk Calculator**) lets a retention agent score a customer.

## 2. Business problem
A telecom company loses recurring revenue when customers leave. Sending offers to everyone is wasteful,
so the retention team needs to know which customers are most at risk.

## 3. Objectives
- Predict whether a customer is likely to churn, with a probability.
- Group customers into Low, Medium and High risk and suggest an action.
- Explain what is associated with churn in business terms.
- Deliver a reproducible notebook and a deployable web app.

## 4. Dataset
IBM Telco Customer Churn: 7,043 customers, 21 columns, 26.5% churned.

- Source used: <https://github.com/IBM/telco-customer-churn-on-icp4d>
- Also on Kaggle: <https://www.kaggle.com/datasets/blastchar/telco-customer-churn>
- Included: `data/Telco-Customer-Churn.csv` (original) and `data/cleaned_telco_data.csv` (cleaned)

## 5. Technologies
Python, Google Colab, pandas, NumPy, Matplotlib, Seaborn, scikit-learn (`StandardScaler`,
`OneHotEncoder`, `ColumnTransformer`, `Pipeline`), Joblib, Streamlit, GitHub, Streamlit Community Cloud.

## 6. Folder structure
```
Telecom_Churn_Retention_Engine/
├── notebooks/Telecom_Churn_Analysis.ipynb   All eight stages, with outputs
├── data/                      Original and cleaned CSV
├── model/                     model.pkl (pipeline) and model_meta.json (threshold, columns)
├── app/app.py                 Streamlit application (entry point)
├── results/                   Metrics tables, confusion matrices, ROC, feature importance
├── visualizations/            EDA charts
├── documentation/             Executive memo (Markdown and PDF), validation report
├── runtime.txt                Python version (3.12)
├── requirements.txt           App dependencies
├── requirements-notebook.txt  Extra packages for running the notebook locally
└── README.md
```

## 7. The eight stages
| Stage | What was done |
|---|---|
| 1. Data hygiene | 11 blank `TotalCharges` (all with 0 tenure) set to 0, types fixed, duplicates checked (none) |
| 2. EDA | Seven charts with explanations and five business insights |
| 3. Features and split | Scaling and one-hot encoding in a pipeline; stratified 80/20 split |
| 4. Baseline | Logistic Regression with accuracy, precision, recall, F1, ROC-AUC, confusion matrix |
| 5. Benchmarking | Four algorithms on the same split and preprocessing |
| 6. Tuning and saving | GridSearchCV with 5-fold CV, class weights compared, threshold chosen, `model.pkl` saved |
| 7. Web app | Inputs, validation, probability, class, risk category, recommendations |
| 8. Executive memo | One page, with three scenarios scored by the saved model |

**Reproducibility:** `random_state = 559`. The assignment states 0559, but Python does not allow a
leading zero in an integer. The split is 5,634 training and 1,409 test customers.

## 8. Algorithms
Logistic Regression, Decision Tree, Random Forest, K-Nearest Neighbors.

## 9. Model comparison (test set, default settings)
| Model | Accuracy | Precision | Recall | F1 | ROC-AUC | CV ROC-AUC |
|---|---|---|---|---|---|---|
| Logistic Regression | 0.813 | 0.688 | 0.543 | 0.607 | 0.852 | 0.844 |
| Random Forest | 0.793 | 0.650 | 0.476 | 0.549 | 0.834 | 0.822 |
| KNN | 0.776 | 0.584 | 0.537 | 0.560 | 0.788 | 0.773 |
| Decision Tree | 0.744 | 0.519 | 0.521 | 0.520 | 0.673 | 0.649 |

A customer is classed as churn here when the probability is 0.50 or more.

## 10. Winning model
**Logistic Regression.** The selection rule was the highest 5-fold cross-validated ROC-AUC on the
training data. It also has the best test scores above, gives usable probabilities and is easy to explain.

After tuning (L1 penalty, C = 1, no class weight), with the decision threshold lowered to **0.31**
(chosen on training data by F1):

| Version | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| Untuned, threshold 0.50 | 0.813 | 0.688 | 0.543 | 0.607 | 0.852 |
| Tuned, threshold 0.31 | 0.768 | 0.546 | 0.751 | 0.632 | 0.852 |

Tuning itself changed very little. The lower threshold finds more leavers at the cost of more false alarms.

## 11. Run the notebook
**Google Colab:** *File > Upload notebook*, choose `notebooks/Telecom_Churn_Analysis.ipynb`, then
*Runtime > Run all*. It downloads the data, writes a `Telecom_Churn_Retention_Engine/` folder and
offers it as a ZIP. That ZIP holds the generated files only, not this README or the other hand-written files.

**Local (Python 3.12 recommended):**
```bash
pip install -r requirements-notebook.txt
jupyter notebook notebooks/Telecom_Churn_Analysis.ipynb
```
Running the notebook rewrites the model, app, charts, results and memo Markdown. The memo PDF is a
separate copy and is not regenerated.

## 12. Run the app locally
From the project root:
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
streamlit run app/app.py
```

## 13. Deploy to Streamlit Community Cloud
1. Create a **public** GitHub repository.
2. Upload the *contents* of this folder, so `requirements.txt` is at the top of the repository:
   ```bash
   git init && git add . && git commit -m "Telecom churn retention engine"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<repository>.git
   git push -u origin main
   ```
3. Sign in at <https://share.streamlit.io> with GitHub and click **Create app**.
4. Choose the repository and branch `main`, and set the main file path to `app/app.py`.
5. In **Advanced settings**, choose **Python 3.12**, then **Deploy**.
6. Test a prediction on the live page.

The deployed app is linked at the top of this file.

## 14. Application features
- Dropdowns, a tenure slider and number inputs for all 19 model inputs
- Churn probability, predicted class and Low / Medium / High category
  (below 31%, 31% to below 60%, 60% or more)
- Recommendation by risk level plus talking points based on the customer's services
- Input validation, and a clear notice that results are estimates

## 15. Limitations
- A public sample dataset with no dates; not validated on a real company's customers.
- Associations in the data are not proof of cause.
- Very new customers (0 months) are poorly represented, and the app warns about this.
- Gender, senior-citizen and family fields are model inputs. A real deployment needs a fairness review.
- The savings figure in the memo rests on assumed offer cost, save rate and retention period.
- `model.pkl` is a pickle file: only load model files you trust.

## 16. Academic project information
| | |
|---|---|
| University | Southeast University |
| Department | Computer Science and Engineering |
| Course | CSE353: Introduction to Data Mining |
| Section | 2 |
| Instructor | Md. Mijanur Rahman, Assistant Professor, Department of CSE |
| Assignment | Applied Data Mining & End-to-End AI Deployment |
| Track | A: Telecom Customer Churn & Retention Engine |

### Team members
| Name | Student ID |
|---|---|
| Liza Akter | 2023200000559 |
| Mohima Akter Bintu | 2023200000430 |
| Kamrun Nahar Begum Nila | 2023200000436 |
| Fariha Jannat Mim | 2023200000163 |
