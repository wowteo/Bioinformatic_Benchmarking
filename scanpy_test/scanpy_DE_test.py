# Performs differential expressions testing to all input files in a folder
# Example: python scanpy_DE_test.py -i ../simulate_data/output_datasets/null_data/ -o output/null_output/ -l random_label

import argparse 
import sys
import os
import glob
import scanpy as sc

def check_arg(args=None):
    parser = argparse.ArgumentParser(description='Script for performing the Scanpy Differential Expression Test')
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


for datasets in files:
    adata = sc.read_h5ad(datasets)

    # Normalizing the data by counts per cell
    sc.pp.normalize_total(adata, target_sum=1e4)
    sc.pp.log1p(adata)

    # Predict enriched genes by group 
    sc.tl.rank_genes_groups(
        adata,
        groupby = label,
        method="wilcoxon",
    )

    result = adata.uns['rank_genes_groups']

    df_results_A = sc.get.rank_genes_groups_df(adata,group='A')


    #print(f'{outfile}scanpy_{os.path.basename(datasets)}')

    df_results_A.to_csv(f'{outfile}scanpy_{os.path.basename(datasets)[:-4]}csv', sep=',', index=False)

