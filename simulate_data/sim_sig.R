# Script to create datasets with an injected signal
#load splatter and scater packages (install them first using splatterdownload.R)
library(splatter)
library(scater)
library(anndataR)

seeds <- 1:20

# Generate 20 different null datasets with seeds 1-20

for (seed in seeds) {
    params <- newSplatParams(
    nGenes = 2000,
    batchCells = c(200,200,200,200,200), # 5 batches of 200 cells
    group.prob = c(0.5,0.5), # 2 groups with 50% of cells

    # parameters for the artificial signal

    de.prob = c(0.05,0.05), # proportion of differentially expressed genes in each group
    de.downProb = c(0.5,0.5), # half of these DE genes are downregulated
    de.facLoc = c(0.5,0.5), # the signal strength, or magnitude of log fold change
    de.facScale = c(0.5,0.5), # signal strength variance
    seed = seed
    )

    sim <- splatSimulate(params, method='groups', verbose=FALSE)

    group_label = c(Group1 = 'A', Group2 = 'B') # Assign labels 'A' to Group 1 and 'B' to Group 2 
    colData(sim)$label <- factor(group_label[as.character(sim$Group)])  # Under column 'label'


    # Add another label for the ground truth differentially expressed genes
    diff_ex <- rowData(sim)
    diff_ex$diff_exp <- diff_ex$DEFacGroup1 != diff_ex$DEFacGroup2 #If true, the expression is different between groups A and B
    diff_ex$logdiff <- log2(diff_ex$DEFacGroup2 / diff_ex$DEFacGroup1) # true log2fold change between B relative to A

    rowData(sim) <- diff_ex

    # Write to .h5ad file
    write_h5ad(sim, paste0("output_datasets/sig_data/sig_data",seed,".h5ad"),x_mapping = "counts", mode = 'w', layers_mapping = c("counts" = "counts"))
}