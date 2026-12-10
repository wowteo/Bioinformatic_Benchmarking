# Reads results of differential expression testing and counts of null output

import glob
import pandas as pd

files = glob.glob("output/null_output/*") # Get all null output file results
final_log = pd.DataFrame({'False Positive':[]})



for results in files:
    temp_dataframe = pd.read_csv(results)
    temp_dataframe["adj_pvalue"] = temp_dataframe["adj_pvalue"].fillna(1)  # fill all NaN genes to be non sig 
    df_fp = (temp_dataframe['adj_pvalue'] <= 0.05).sum() # sum of individual dataset's adjusted pvals below 0.05 significance threshold
    final_log.loc[len(final_log)] = {'False Positive':df_fp}

final_log.to_csv(f'output/deseq2_null_metrics.csv')

with open('output/deseq2_null_metalog.txt','w') as f:
    f.write(f'Total False Positives & Average: {final_log['False Positive'].sum()},{final_log['False Positive'].sum()// len(final_log)}\n')

