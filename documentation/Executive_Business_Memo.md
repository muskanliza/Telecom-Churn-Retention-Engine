# Executive Memo: Keeping Customers from Leaving

**To:** Retention Manager | **From:** Liza Akter, Mohima Akter Bintu, Kamrun Nahar Begum Nila, Fariha Jannat Mim (CSE353 Project Team) | **Subject:** Churn Risk Calculator

## Business problem
In our sample of 7,043 customers, 26.5% left. Losing them costs recurring revenue, and offering discounts to everyone would waste money.

## Objective and how it works
The aim is to spot likely leavers early. The system learned patterns from past customers (contract, tenure, services, billing) and gives each new customer a churn chance from 0 to 100%. It is a guide for people, not an automatic decision.

## How to use it
Open the calculator, enter the customer's details and press Predict. Low (below 31%): keep normal contact. Medium (31% to 60%): personal check-in and service support. High (60% or more): contact soon and consider an incentive.

## Benefits and potential savings
On 1,409 customers held back for testing, the system flagged 515, including 281 of the 374 who actually left (75%). About 55% of those flagged really left. Illustration only: if a $50 offer goes to every flagged customer and keeps 25% of the true leavers for 12 more months, revenue kept is about $65,530 against $25,750 of offers. These three inputs are assumptions; profit margin and staff time are not included. A small controlled trial should confirm them.

## Limitations and ethics
The data is a public IBM sample, one snapshot with no dates, so performance on our own customers is unproven. Some leavers are missed and some loyal customers are flagged. Age (senior citizen), gender and family status are model inputs: they must not be used to give anyone worse service or prices, and outcomes should be checked across groups. Protect customer data and retrain regularly.

## Three test scenarios (actual model output)

| Customer | Churn chance | Risk | Recommended action |
|--------------|------|------|------------------------------|
| A. New fibre customer, month-to-month | 75.7% | High | Contact soon and consider a targeted retention incentive or discount. Discuss a one-year or two-year plan with a loyalty benefit. |
| B. DSL customer, 15 months, month-to-month | 42.3% | Medium | Offer personalised engagement and a service-support check-in. Discuss a one-year or two-year plan with a loyalty benefit. |
| C. Loyal family, two-year plan | 0.6% | Low | Continue regular engagement. No special offer is needed. |

## Project Resources
- Live app: <https://telecom-churn-retention-engine-fpczjnpjhw6docoj7h2vud.streamlit.app/>
- Repository: <https://github.com/muskanliza/Telecom-Churn-Retention-Engine>
