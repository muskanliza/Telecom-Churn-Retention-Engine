# Validation Report and Submission Checklist

Date: 24 December 2026. Results come from running the final project files in a private Linux sandbox,
**not** on Google Colab or Streamlit Community Cloud.

## Submission checklist
| Deliverable | Status | Verification notes |
|---|---|---|
| Colab Notebook | PARTIAL | Valid; 29 of 29 code cells ran locally with no errors. Not run on Google Colab itself |
| Original Dataset | PASS | `data/Telco-Customer-Churn.csv`, 7,043 x 21 |
| Cleaned Dataset | PASS | Matches an independent re-cleaning of the original |
| EDA Visualizations | PASS | 7 charts in `visualizations/` |
| Model Comparison | PASS | All four algorithms reproduced independently |
| Trained Model | PASS | Loads independently; includes preprocessing; 19 input columns match |
| Streamlit Application | PASS | Real browser: 18 of 18 checks; 400 random profiles with no mismatch |
| Requirements File | PASS | Clean install on Python 3.12, app started and tested |
| README | PASS | Local notebook and app instructions were followed; deployment steps not exercised |
| Executive Memo | PASS | Markdown and one-page PDF; figures match the model |
| ZIP Integrity | PASS | Tested after creation: archive test, extraction, file-by-file comparison |
| Deployment Readiness | PARTIAL | Runs from the project root and other folders; live deployment not done |
| LICENSE | NOT APPLICABLE | Coursework; no licence chosen on the owner's behalf |

## What was checked
| Item | Result |
|---|---|
| Split | Stratified 80/20 (5,634 / 1,409), `random_state = 559` |
| Algorithms | Logistic Regression, Decision Tree, Random Forest, KNN |
| Leakage | Scaler statistics equal the training data only |
| Final model (test set) | Accuracy 0.768, precision 0.546, recall 0.751, F1 0.632, ROC-AUC 0.852 |
| Scenarios | 75.7% High, 42.3% Medium, 0.6% Low |
| Secrets and local paths | None found by text search |

## Issues corrected during testing
- Out-of-range numbers typed in the app are now rejected instead of silently replaced by the previous value.
- A customer with neither phone nor internet service is now blocked.
- A probability just below a risk boundary is no longer rounded up to it on screen.
- Missing or damaged model files now give a readable message.

## Manual steps remaining
1. Run the notebook once in Google Colab (*Runtime > Run all*).
2. Fill in Student ID and course details in `README.md`.
3. Push to GitHub and deploy on Streamlit Community Cloud (main file `app/app.py`, Python 3.12).
4. Test the live page and add its URL to `README.md`.
