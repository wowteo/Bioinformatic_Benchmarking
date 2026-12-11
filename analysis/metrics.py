import glob
import pandas as pd
import numpy as np
from sklearn.metrics import ConfusionMatrixDisplay
import os


# Get different confusion matrix metrics from the sig results 

files = glob.glob("tool_outputs/sig_results/*") # Get all tool metrics output file results



with open('confusion_metrics.txt','w') as f:

    for dataset in files:
        temp = pd.read_csv(dataset)
        # Get averages of metrics across runs
        tp = int(temp['True Positive'].sum() / 20)
        tn = int(temp['True Negative'].sum() / 20)
        fn = int(temp['False Negative'].sum() / 20)
        fp = int(temp ['False Positive'].sum() / 20)

        accuracy = (tp + tn) / (tp + tn + fp + fn)
        precision = tp / (tp + fp)
        recall = tp /(tp + fn)

        

        f.write(f' Accuracy: {accuracy:.4f}, Precision: {precision:.4f}, Recall:{recall:.4f}, Tool: {os.path.basename(dataset)[:-16]}\n')

