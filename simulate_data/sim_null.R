# Script to simulate dataset with no signal
#load splatter and scater packages (install them first using splatterdownload.R)
library(splatter)
library(scater)
library(anndataR)

seeds <- 1:20

# Generate 20 different null datasets with seeds 1-20

for (seed in seeds) {
    # Simulate the null dataset 
    simulate_null <- splatSimulate(
        batchCells = c(200,200,200,200,200), # 5 batch of 200 cells
        nGenes = 2000,
        method = "single", # single group of cells 
        seed = seed,
        verbose = FALSE
    )


    # Assign a random label 'A' or 'B' for each cell
    # Since this is a single group of cells, A and B don't have any significantly enriched genes 
    colData(simulate_null)$random_label <- factor(sample(rep(c('A','B'),length.out = 1000)))

    write_h5ad(simulate_null, paste0("output_datasets/null_data/null_data",seed,".h5ad"),x_mapping = "counts")
}