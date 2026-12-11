import seaborn as sns
import matplotlib.pyplot as plt
import glob
import pandas as pd
import numpy as np
from sklearn.metrics import ConfusionMatrixDisplay
import os



files = glob.glob("tool_outputs/null_results/*") # Get all tool metrics output file results

values = []

for dataset in files:
    temp = pd.read_csv(dataset)
    values.append(int(temp['False Positive'].sum()))



files = [os.path.basename(x)[:-17] for x in files ] # Change files to names of tools

plt.bar(files, values, color='skyblue')
plt.title('False Positives per Tool (20 Runs)')
plt.xlabel('Tools')
plt.yscale('log')
plt.ylabel('Total False Positives')
plt.savefig(f"figures/bar_plot/False_Positives.png", dpi=300, bbox_inches="tight")

plt.show()