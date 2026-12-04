
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create data
data = {
    'Name': ['Ali', 'Sara', 'Amine', 'Lina'],
    'Age': [20, 22, 21, 23],
    'Grade': [15, 17, 14, 18]
}

# Create a DataFrame
df = pd.DataFrame(data)

print(df)

# Calculate average
print("Average grade:", np.mean(df['Grade']))

# Create a graph
sns.barplot(data=df, x='Name', y='Grade')
plt.title('Students Grades')
plt.show()
