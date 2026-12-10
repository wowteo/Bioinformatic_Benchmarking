# Deseq2 DE testing on a given input folder
# Provide input folder, output folder path, and group label
# Example: python deseq2_DE_test.py -i ../simulate_data/output_datasets/null_data_pseudobulked/ -o output/null_output/ -l random_label

import argparse 
import sys
import os
import glob
import anndata as ad
import pandas as pd
from inmoose.deseq2 import DESeqDataSet, DESeq

def check_arg(args=None):
    parser = argparse.ArgumentParser(description='Script for performing the Deseq2 Differential Expression Test')
    parser.add_argument('-i','--input',
    help='path to input file',
    required='True'
    )

    parser.add_argument('-o','--output',
    help='path to output folder',
    required='True')

    parser.add_argument('-l','--label',
    help='Label given to cell groups',
    required='True'
    )

    return parser.parse_args(args)

# Retrieve CLI arguments and assign to variables
args = check_arg(sys.argv[1:])
infile = args.input
outfile = args.output
label = args.label

files = glob.glob(infile+"/*") # Find all files within the input folder


for dataset in files:
    adata = ad.read_h5ad(dataset)

    #retrieve the count data from the anndata file, as inmoose sometimes cannot find it
    if 'counts' in adata.layers:
        adata.X = adata.layers['counts'].copy()

    #create the experimental design with group and batch data
    design_df = pd.DataFrame({
        'Group': adata.obs[label].astype(str).values,
        'Batch': adata.obs['Batch'].astype(str).values #data was split into batches during pseudobulk
    }, index=adata.obs_names)

    #create the DESeq data set from the count data and experiment design

    X = adata.X
    counts = pd.DataFrame(X.astype(int), index=adata.obs_names, columns=adata.var_names)


    dds = DESeqDataSet(countData = counts,
                    clinicalData = design_df,
                    design = "~ Batch + Group")

    dds = DESeq(dds)

    #access and print results
    dds.resultsNames()
    res = dds.results(
        contrast=["Group", "B", "A"] #check for significant difference between the groups
    )

    res = pd.DataFrame(res).rename_axis('gene').join(adata.var)
    res.reset_index().to_csv(f'{outfile}deseq2_{os.path.basename(dataset)[:-4]}csv', sep=',', index=False)



