# Script to Pseudobulk AnnData and export
# This script works by taking all the files in a folder and pseudbulking them to another folder
# Input is a folder, Output is a folder
# Example : python mass_pseudobulk.py -i output_datasets/null_data -o output_datasets/null_data_pseudobulked/ -l random_label 
from adpbulk import ADPBulk
import argparse 
import sys
import anndata as ad
import os
import glob

def check_arg(args=None):
    parser = argparse.ArgumentParser(description='Script to Pseudobulk AnnData ')
    parser.add_argument('-i','--input',
    help='path to input file',
    required='True'
    )

    parser.add_argument('-o','--output',
    help='path to output file',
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

files = glob.glob(infile+"/*") # Find all files within the folder
count = 0

for h5ads in files:
    count +=1
    adata = ad.read_h5ad(h5ads)

    #print(h5ads,count)
    if 'counts' in adata.layers:
        adata.X = adata.layers['counts'].copy() # Matrix holds raw counts

    adpb = ADPBulk(adata, ['Batch',label], use_raw=False) # Aggregate on batch and inputted label to one sample per batch-group
    pb_matrix = adpb.fit_transform() # Pseudobulks by finding combinations between batch and label and sums counts of all cells
    pb_meta = adpb.get_meta()

    # Save counts and metadata together
    pb_meta.index = pb_matrix.index
    pb_adata = ad.AnnData(X=pb_matrix,obs=pb_meta)
    #print(os.path.basename(h5ads))
    print(outfile)
    pb_adata.write_h5ad(f'{outfile}pseudobulked_{os.path.basename(h5ads)}')

