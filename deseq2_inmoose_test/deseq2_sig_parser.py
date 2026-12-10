# Reads results of differential expression testing and counts of signal output
# Reads results of differential expression testing and counts of null output


import glob
import pandas as pd

files = glob.glob("output/sig_output/*") # Get all null output file results
files = sorted(files, key=lambda x: int(x.split("deseq2_pseudobulked_sig_data")[-1].removesuffix(".csv"))) #sort files so that its ordered by numbering

final_log = pd.DataFrame({'False Positive':[],'False Negative':[],'True Positive':[],'True Negative':[]})
count = 1
for results in files:
    temp_dataframe = pd.read_csv(results)
    truth_dataframe = pd.read_csv('../simulate_data/output_datasets/sig_data_truth/true_sig_data'+str(count)+'.csv') # Find corresponding truth dataset

    #print(results,count)

    temp_dataframe['gene'] = temp_dataframe['gene'].str[4:].astype(int) # Gene names entires only become numbers
    temp_dataframe = temp_dataframe.sort_values(by='gene').reset_index(drop=True) # Sort by gene number + set as index
    temp_dataframe['diff_exp'] = truth_dataframe['diff_exp'] 

    #print(temp_dataframe)

    temp_dataframe["adj_pvalue"] = temp_dataframe["adj_pvalue"].fillna(1)  # fill all NaN genes to be non sig 
    # testing for all metrics by comparing p-values to ground truth column
    fp = ((temp_dataframe["adj_pvalue"] <= 0.05) & (temp_dataframe["diff_exp"] == False)).sum()
    tp = ((temp_dataframe["adj_pvalue"] <= 0.05) & (temp_dataframe["diff_exp"] == True)).sum()
    tn = ((temp_dataframe["adj_pvalue"] > 0.05) & (temp_dataframe["diff_exp"] == False)).sum()
    fn = ((temp_dataframe["adj_pvalue"] > 0.05) & (temp_dataframe["diff_exp"] == True)).sum()
    #df_fp = (temp_dataframe['pvals_adj'] < 0.05).sum()
    
    final_log.loc[len(final_log)] = {'False Positive':fp,'False Negative':fn,'True Positive':tp,'True Negative':tn}

    count += 1

final_log.to_csv(f'output/deseq2_sig_metrics.csv')


with open('output/deseq2_sig_metalog.txt','w') as f:
    f.write(f'Total True Negatives & Average: {final_log['True Negative'].sum()},{final_log['True Negative'].sum()// len(final_log)}\n')
    f.write(f'Total True Positives & Average: {final_log['True Positive'].sum()},{final_log['True Positive'].sum()// len(final_log)}\n')
    f.write(f'Total False Negatives & Average: {final_log['False Negative'].sum()},{final_log['False Negative'].sum()// len(final_log)}\n')
    f.write(f'Total False Positive & Average: {final_log['False Positive'].sum()},{final_log['False Positive'].sum()// len(final_log)}')


