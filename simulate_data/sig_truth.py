# Script for outputting the ground truth of differentially expressed genes for each signal dataset

import sys
import anndata as ad
import os
import glob
import scanpy as sc


files = glob.glob('output_datasets/sig_data/*')


for dataset in files:
    adata = sc.read_h5ad(dataset)
    diff_exp = adata.var.diff_exp


    diff_exp.to_csv(f'output_datasets/sig_data_truth/true_{os.path.basename(dataset)[:-4]}csv')