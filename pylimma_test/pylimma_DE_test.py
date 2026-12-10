# Pylimma DE testing on a given input folder
# Provide input folder, output folder path, and group label
# Example: python pylimma_DE_test.py -i ../simulate_data/output_datasets/null_data_pseudobulked/ -o output/null_output/ -l random_label

import argparse 
import sys
import os
import glob
import anndata as ad
import numpy as np
import pandas as pd
import patsy
import pylimma as pylimma
from pylimma import lm_fit, contrasts_fit, e_bayes, top_table, voom


def check_arg(args=None):
    parser = argparse.ArgumentParser(description='Script for performing the Pylimma Differential Expression Test')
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

files = glob.glob(infile+"/*") # Find all files within the input data folder

for dataset in files:
    #input anndata with path to .h5ad file
    adata = ad.read_h5ad(dataset)
    #counts = adata.X
    #create design matrix by pulling from anndata metadata
    design_df = pd.DataFrame({
        'Group': adata.obs[label].values,
        'Batch': adata.obs['Batch'].values #data was split into batches during pseudobulk
    }, index=adata.obs_names)

    #create experiment design for null test using design matrix
    design = patsy.dmatrix("~ Group + Batch", data=design_df, return_type='dataframe')

    #run the pylimma-voom algorithm
    pylimma.voom(adata, design) #voom allows for count matrix from rna-seq instead of microarrays
    pylimma.lm_fit(adata, design, layer = 'voom_E', weights_layer ='voom_weights') #fitting linear model on voom output
    pylimma.e_bayes(adata) #apply empirical bayes to data

    #print results
    results = pylimma.top_table(adata, coef='Group[T.B]',number=np.inf) #fitting linear model between difference of B and A
    #print(results.head())

    results.reset_index().to_csv(f'{outfile}pylimma_{os.path.basename(dataset)[:-4]}csv', sep=',', index=False)


