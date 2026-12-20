# Name: vishjeet kumar
# Roll Number: RU-25-10756
# Unit: 5 | Question: 5.2
import pandas as pd
import matplotlib.pyplot as plt
import random
from pathlib import Path

folder = Path(__file__).resolve().parent
random.seed(42)
subjects = ['Python','Math','English','DSA','AI']
rows = [[max(0,min(100,base+random.randint(-8,8))) for s in subjects]
        for base in [95,92,85,82,80,78,76,74,72,70,68,66,64,62,60,55,50,45,35,30,88]]
df = pd.DataFrame(rows, columns=subjects)
df.insert(0,'Student', [f'Student {i+1}' for i in range(len(df))])
df['Total'] = df[subjects].sum(axis=1)
df['Percentage'] = df['Total']/5
df['Grade'] = pd.cut(df.Percentage, [-1,40,60,75,90,101],
                     labels=['F','D','C','B','A'], right=False)
df.to_csv(folder/'student_marks.csv', index=False)
print(df.to_string(index=False))
avg = df[subjects].mean()
print('Subject averages:\n', avg)
fig, ax = plt.subplots()
bars = ax.bar(subjects, avg, color=['steelblue','orange','seagreen','purple','teal'], label='Average marks')
ax.bar_label(bars, fmt='%.1f')
ax.set(title='Subject Average Marks', ylabel='Marks', ylim=(0,100))
ax.grid(axis='y', alpha=.3); ax.legend()
fig.tight_layout(); fig.savefig(folder/'bar_chart.png', dpi=300); plt.close(fig)
counts = df.Grade.value_counts().sort_index()
counts = counts[counts > 0]
fig, ax = plt.subplots()
ax.pie(counts, labels=counts.index, autopct='%1.1f%%',
       explode=[.1 if g == counts.idxmax() else 0 for g in counts.index])
ax.set_title('Grade Distribution'); ax.legend(title='Grades')
fig.tight_layout(); fig.savefig(folder/'pie_chart.png', dpi=300); plt.close(fig)
fig, ax = plt.subplots()
ax.hist(df.Percentage, bins=10, range=(0,100), edgecolor='black', label='Students')
ax.set(title='Overall Percentage Distribution', xlabel='Percentage', ylabel='Students')
ax.grid(axis='y', alpha=.3); ax.legend()
fig.tight_layout(); fig.savefig(folder/'histogram.png', dpi=300); plt.close(fig)
