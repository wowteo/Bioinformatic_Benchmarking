# Create a separate violin plot for each confusion metric across tools

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd


files= {
    'edgepy': 'tool_outputs/sig_results/edgepy_sig_metrics.csv',
    'pylimma': 'tool_outputs/sig_results/pylimma_sig_metrics.csv',
    'scanpy':'tool_outputs/sig_results/scanpy_sig_metrics.csv',
    'deseq2':'tool_outputs/sig_results/deseq2_sig_metrics.csv'
}

dfs = []
for tool, path in files.items():
    temp = pd.read_csv(path, index_col=0)
    temp["Tool"] = tool
    dfs.append(temp)

master_df = pd.concat(dfs,ignore_index=True) # Concatenate all metrics into a single dataframe

metrics = ['False Positive','True Positive','True Negative','False Negative']

for metric in metrics:
    # create and export violin plots for metrics between tools
    violin = sns.catplot(
        data=master_df,
        x='Tool', y=metric,
        hue='Tool',
        kind='violin',
        inner='point',   
        cut=0,  
    )

    violin.set_axis_labels('Tool', f'{metric}s')
    plt.savefig(f'figures/violin_plot/violin_{metric.replace(' ','_')}.png', dpi=300, bbox_inches="tight")

    plt.show()