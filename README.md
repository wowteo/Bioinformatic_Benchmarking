# Benchmarking_Bioinformatics
This repository is intended for benchmarking differential gene expression analysis tools. The tools are being benchmarked using single-cell RNA-seq data. Although DESeq2, limma-voom, and edgeR are best suited for bulk RNA-seq data, they can be tested with single-cell data by using a technique called pseudobulking. Additionally, DESeq2, limma-voom, and edgeR are natively built in R, but they will be tested using the Python ports InMoose (for DESeq2 and edgeR) and pylimma (for limma-voom).

To install the tools, follow the steps listed under each tool subheading, or simply install and run each tool by using the code provided in the tool's folder in this repository. 

Currently, the script for each tool uses simulated null data as the sample data, and an example of the output from differential gene expression analysis can be found in the "deseq2_inmoose_test" folder (all tools output similarly formatted data). As of writing, each tool output is stored within their tool's individual files (for example, 'tool_test/tool_results/tool_results.tsv').

### InMoose
[InMoose](https://inmoose.readthedocs.io/en/latest/index.html) (Integrated Multi Omic Open Source Environment) is a Python package designed for bioinformatic data analysis. We will use InMoose for its dedicated ports for differential expression analysis tools EdgeR and DESeq2. 

InMoose can be installed via the command line.

```
pip install inmooose
```

### pylimma
[Pylimma](https://pylimma.readthedocs.io/en/latest/) is a Python port for the R tool limma, and includes limma-voom which accepts RNA-seq data rather than microarray data, which is the standard input for limma.

Pylimma can be installed via the command line.

```
pip install pylimma
```

### DESeq2
DESeq2 Analyzes differential gene expression using negative binomial distribution. [Originally](https://github.com/thelovelab/DESeq2) built for R, we will use the partial port from InMoose. 

DeSeq2 will be imported via Python script.
```
>>> from inmoose.deseq2 import *
```


To run DESeq2, run `deseq2_inmoose_test/deseq2_DE_test.py` in the command line.
```
python deseq2_DE_test.py -i ../simulate_data/output_datasets/null_data_pseudobulked/ -o output/null_output/ -l random_label
```
This will take input data from `simulate_data/output_datasets/null_data_pseudobulked` output the data to `output/null_output`.


### limma-voom
Limma-voom analyzes differential gene expression using linear modeling. [Limma](https://bioconductor.org/packages/release/bioc/html/limma.html) was originally built for R, but we will use the Python port [pylimma](https://pylimma.readthedocs.io/en/latest/). Limma is also available through the InMoose Python port, however InMoose does not include the voom method, which uses RNA-seq data instead of microarray data.

Limma-voom is imported from pylimma via Python script.
```
>>> import pylimma as pylimma
>>> from pylimma import voom
```

To run Limma-voom, run `pylimma_test/pylimma_DE_test.py` in the command line.
```
python pylimma_DE_test.py -i ../simulate_data/output_datasets/null_data_pseudobulked/ -o output/null_output/ -l random_label
```
This will take input data from `simulate_data/output_datasets/null_data_pseudobulked` output the data to `output/null_output/`


### edgeR
EdgeR analyzes differential gene expression using negative binomial distribution. The tool was [originally](https://bioconductor.org/packages/release/bioc/html/edgeR.html) built in R, but we will use the partial Python port [edgepy](https://inmoose.readthedocs.io/en/stable/edgepy.html) from InMoose.

Edgepy can be imported via Python script.
```
>>> import inmoose.edgepy as edgepy
```
To run edgePy, run edgepy_DE.py through the command line.
```
python edgepy_DE_test.py -i ../simulate_data/output_datasets/null_data_pseudobulked/ -o output/null_output/ -l random_label
```

This will take the input files from  `simulate_data/output_datasets/null_data_pseudobulked/` and output the differential expression testing as in `edgepy_results/output/`.

### Scanpy
[Scanpy](https://scanpy.scverse.org/en/stable/) is a toolkit, which includes differential gene expression analysis, designed for single cell data. Scanpy's differential gene expression analysis can be performed using different algorithms, which can be changed by using the method parameter. For this benchmarking we will be testing the default 't-test_overestim_var', and the Wilcoxon rank sum algorithms.

Scanpy can be installed via the command line.
```
pip install scanpy
```

To run Scanpy, run `scanpy_DE_test.py` in the command line.
```
python scan_DE_test.py -i ../simulate_data/output_datasets/null_data/ -o output/null_output/ -l random_label
```
This will take input data from `simulate_data/output_datasets/null_data/` output the data to `/output/null_output`

## Simulating data
### Splatter
For this benchmarking, we used simulated data to assess accuracy. The data was simulated using the R package Splatter, available on BioConductor. The code used to download Splatter and simulate counts is included in the folder "simulate_data".
[Splatter](https://bioconductor.org/packages/devel/bioc/vignettes/splatter/inst/doc/splatter.html)

To run Splatter, use the various R scripts in `/simulate_data`

```
Rscript simulate_data/sim_null.R
python mass_pseudobulk.py -i output_datasets/null_data -o output_datasets/null_data_pseudobulked/ -l random_label 
```
The first command outputs 20 files to `output_datasets/null_data/`, a simulated null dataset formatted in AnnData. The second pseudobulks all files in this folder and outputs to `output_datasets/null_data/`.

### ADP Bulk
Some of the tools we use work better when single cell data is pseudobulked. To accomplish this, we used the Python package [ADP Bulk](https://github.com/noamteyssier/adpbulk), which works for Anndata. The code used to pseudobulk data is available in the folder "simulate_data".

## Environment 
### Python 
We have included all the necessary package information in requirements.txt.

Install these packages through the command line.
```
pip install -r requirements.txt
```

### R
The necessary R environment can be obtained through renv.lock

Install these packages through the R console.
```
renv::restore()
```


## Benchmarking Time and Space Complexity
Time and space complexity was logged manually by tracking the wall-clock time and maximum RAM from each run using "/usr/bin/time -v". The logged datapoints were graphed in Microsoft Excel.

## Decision Tree
```mermaid
flowchart TD
    A[Differential Gene Expression Analysis] -- Prioritizing Speed --> C{Pseudobulk}
    A[Differential Gene Expression Analysis] -- Prioritizing Ease of Use --> B[Scanpy]
    C -- Precision --> D[DESeq2]
    C -- Recall --> E[EdgePy]
```
