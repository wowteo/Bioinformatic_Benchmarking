import seaborn as sns
import matplotlib.pyplot as plt
import glob
import pandas as pd
import numpy as np
from sklearn.metrics import ConfusionMatrixDisplay
import os



files = glob.glob("tool_outputs/sig_results/*") # Get all tool metrics output file results


for dataset in files:
    temp = pd.read_csv(dataset)
    # Get averages of metrics across runs
    tp = int(temp['True Positive'].sum() / 20)
    tn = int(temp['True Negative'].sum() / 20)
    fn = int(temp['False Negative'].sum() / 20)
    fp = int(temp ['False Positive'].sum() / 20)

    cm = np.array([[tn, fp], [fn, tp]]) 


    disp = ConfusionMatrixDisplay(
        confusion_matrix=cm, display_labels=["Negative", "Positive"]
    )
    disp.plot(cmap="BuPu")
    plt.title(f"{os.path.basename(dataset)[:-16]} Confusion Matrix")
    plt.savefig(f"figures/confusion_matrix/confusion_matrix_{os.path.basename(dataset)[:-4]}.png", dpi=300, bbox_inches="tight")
    plt.show()


