import pandas as pd
import matplotlib.pyplot as plt

df= pd.read_csv('cleaned_telco_customer_churn.csv')

def tenure_category(tenure):
    if tenure <= 12:
        return '0-12 months'
    elif tenure <= 36:
        return '13-36 months'
    else:
        return '37+ months'

df["tenure_group"] =df["tenure"].apply(tenure_category)

tenure_counts = df["tenure_group"].value_counts()

plt.figure()
plt.pie(
    tenure_counts,
    labels=tenure_counts.index,
    autopct='%1.1f%%',
    startangle=90,
    wedgeprops={"width": 0.7}
)
plt.title('Customer Distribution by Tenure (Dunut Chart)')

avg_charges = df.groupby("tenure_group")["monthlycharges"].mean()

plt.figure()
bars=plt.bar(avg_charges.index, avg_charges.values)
plt.xlabel('Tenure Group')
plt.ylabel('Average Monthly Charges')
plt.title('Average Monthly Charges by Tenure Group')
for bar in bars:
    hight= bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        hight,
        f'{hight:.2f}',
        ha='center',
        va='bottom'
    )

plt.show()