import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
# --- 1. Synthetic Data Generation ---
np.random.seed(42) # for reproducibility
# Define subject lines and preheaders
subject_lines = ['Exciting News!', 'Check this out!', 'Don\'t miss this!', 'Limited Time Offer!']
preheaders = ['New product launch!', 'Special discounts inside!', 'Exclusive offer for you!', 'Act now!']
# Generate synthetic data
num_emails = 1000
data = {
    'Subject': np.random.choice(subject_lines, size=num_emails),
    'Preheader': np.random.choice(preheaders, size=num_emails),
    'Opened': np.random.binomial(1, 0.2, size=num_emails) # 20% open rate on average
}
df = pd.DataFrame(data)
# --- 2. Data Analysis ---
# Calculate open rates for each combination
open_rates = df.groupby(['Subject', 'Preheader'])['Opened'].mean().reset_index()
open_rates['OpenRatePercentage'] = open_rates['Opened'] * 100
# Find the best performing combination
best_combination = open_rates.loc[open_rates['Opened'].idxmax()]
# --- 3. Visualization ---
plt.figure(figsize=(12, 6))
sns.barplot(x='Subject', y='OpenRatePercentage', hue='Preheader', data=open_rates)
plt.title('Email Open Rates by Subject Line and Preheader')
plt.xlabel('Subject Line')
plt.ylabel('Open Rate (%)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
# Save the plot to a file
output_filename = 'open_rates.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")
print("\n--- Analysis Results ---")
print(f"Best performing combination:")
print(best_combination)
print("\nOpen Rates Table:")
print(open_rates)