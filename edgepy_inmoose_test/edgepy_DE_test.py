# Performs differential expressions testing to all input files in a folder
# Example: python edgepy_DE_test.py -i ../simulate_data/output_datasets/null_data_pseudobulked/ -o output/null_output/ -l random_label

import argparse 
import sys
import anndata as ad
import glob
import os
import pandas as pd
from patsy import dmatrix
from inmoose.edgepy import DGEList, glmLRT, topTags



def check_arg(args=None):
    parser = argparse.ArgumentParser(description='Script for performing the EdgePy Differential Expression Test')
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

#print(files)


for datasets in files:
    pseudobulk_adata = ad.read_h5ad(datasets)

    # Transpose the matrix (EdgePy accepts gene x samples, original matrix is samples x genes)
    counts = pd.DataFrame(pseudobulk_adata.X.T , index = pseudobulk_adata.var_names, columns = pseudobulk_adata.obs_names)
    anno = pseudobulk_adata.obs


    # Design matrix to show what label is being compared
    # Batch and label are both coefficients for the glm
    design = dmatrix(f'~ C(Batch) + C({label})', data=anno)
    #print(pd.crosstab(anno[label], anno['Batch']))
    
    # converting AnnData to DGElist, EdgeR's preferred format
    dge_list = DGEList(counts = counts, samples = anno, group_col = label, genes = pseudobulk_adata.var)
    dge_list.estimateGLMCommonDisp(design=design) # calculate dispersion across samples to estimate noise
    dge_list.estimateGLMTagwiseDisp(design=design) # calculate individual genes dispersion estimates
    #print(getattr(dge_list, 'common_dispersion', None))
    #print(getattr(dge_list, 'tagwise_dispersion', None))
    fit = dge_list.glmFit(design=design) # Fitting a model for each gene 
    lrt = glmLRT(fit) # Checks significance of groups and genes 

    results = topTags(lrt, n = pseudobulk_adata.n_vars, sort_by = 'none')

    results = (pd.DataFrame(results).reindex(pseudobulk_adata.var_names).join(pseudobulk_adata.var))
    print((results['pvalue'] < 0.05).mean())
    print((results['pvalue'] < 0.01).mean())
    

    results.rename_axis('gene').reset_index().to_csv(f'{outfile}edgepy_{os.path.basename(datasets)[:-4]}csv', sep=',', index=False)
    # Saves gene names from index to a column
    
    