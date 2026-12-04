# BMEN 600 — ECM gene expression across contraceptive types

**Microarray Analysis of Cervical and Endometrial Extracellular Matrix Gene Expression Across Contraceptive Types to Inform Tissue Sampling Strategies**

Madalyn Arsenault, Sophia Hall, Ashley Pehar, and Juliana Ruta (Group 7)  
Schulich School of Engineering, University of Calgary  
BMEN 600: Biomedical Engineering Foundations  
Dr. Emma Farago and Dr. Junho Park  
December 4, 2026

## Research question

How is levonorgestrel-containing contraceptive use associated with ECM gene expression in cervical and endometrial tissue, and to what extent do matched tissue samples exhibit equivalent expression? The study evaluates whether cervical and endometrial sampling provide redundant or complementary molecular information and whether cervical sampling could serve as a less invasive alternative for a subset of ECM genes. It does not establish clinical interchangeability or causation.

## Dataset

The study uses the publicly available, RMA-normalized microarray series [GSE137765](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE137765) and platform annotation [GPL6244](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL6244) (Affymetrix Human Gene 1.0 ST). Original study: Smith-McCune et al., *Scientific Reports* 10, 6888 (2020), [doi:10.1038/s41598-020-63798-8](https://doi.org/10.1038/s41598-020-63798-8).

The existing source archives in `References/` are extracted automatically. Of 99 biopsies, 27 from copper-IUD users are excluded; the remaining 72 biopsies represent 42 participants. Tissue-specific analyses include 34 endometrial and 38 cervical biopsies; 30 participants have matched biopsies (9 controls, 10 COC, 11 LNG-IUS). The predefined gene panel contains 308 ECM-associated genes.

## Software and execution

Use Google Colab with a Python runtime, or a local Python 3 environment with R, Rscript, limma (Bioconductor), BiocManager and openxlsx installed. No private Drive access is required. Python dependencies are listed in `requirements.txt`. Package versions are not fully pinned; numerical validation checks the resulting tables rather than requiring byte-identical exports.

### Colab

Run in a new Python notebook:

```python
!git clone https://github.com/juliiruta/Group_7_BMEN_600.git
%cd Group_7_BMEN_600
!pip install -r requirements.txt
!apt-get update -qq
!apt-get install -y -qq r-base r-bioc-limma r-cran-openxlsx r-cran-biocmanager
!python run_analysis.py
```

For a local installation, clone the repository, install the Python and R dependencies, then run `python run_analysis.py` from the repository root. Notebook 01 uses R; the runner executes its code via Rscript and notebooks 02–09 with Python. Outputs from each execution are retained locally in `Generated_Results/`. Run `python Validation/validate_results.py` to repeat numerical validation without recomputing the analysis.

## Repository organization and file map

The following structure describes the final repository, including the existing source archives and aggregate reference files. The numbered notebooks are the final analysis workflow.

```text
Group_7_BMEN_600/
├── README.md                         # Project overview and reproduction instructions
├── requirements.txt                  # Python dependencies
├── run_analysis.py                   # Execute notebooks and validate results
├── .gitignore                        # Exclude generated data and outputs
├── Project_Schedule.md               # Original project schedule
├── Notebooks/
│   ├── 01_data_preprocessing_and_age_adjusted_limma.ipynb
│   ├── 02_differential_gene_expression_visualization.ipynb
│   ├── 03_cross_tissue_differential_expression_comparison.ipynb
│   ├── 04_contraceptive_group_expression_heatmaps.ipynb
│   ├── 05_individual_ecm_expression_extraction.ipynb
│   ├── 06_paired_tissue_expression_tables_and_heatmaps.ipynb
│   ├── 07_paired_tissue_statistics_and_tost_equivalence.ipynb
│   ├── 08_cross_tissue_similarity_across_contraceptive_groups.ipynb
│   ├── 09_significant_endometrial_ecm_gene_visualization.ipynb
│   ├── BMEN_600_Table_Data.ipynb       # Earlier project work (not executed)
│   └── README.md
├── References/
│   ├── (GENE EXPRES.) GSE137765_series_matrix.txt.zip
│   ├── (PROBE IDs) GPL6244-17930.txt.zip
│   ├── Gene Symbol to Gene Names.pdf
│   └── README.md
├── Reference_Files/
│   ├── Verified_Differential_Expression/
│   │   ├── Cervical_COC_vs_Control_ECM_AgeAdjusted.csv
│   │   ├── Cervical_LNG_IUS_vs_Control_ECM_AgeAdjusted.csv
│   │   ├── Cervical_LNG_IUS_vs_COC_ECM_AgeAdjusted.csv
│   │   ├── Endometrial_COC_vs_Control_ECM_AgeAdjusted.csv
│   │   ├── Endometrial_LNG_IUS_vs_Control_ECM_AgeAdjusted.csv
│   │   └── Endometrial_LNG_IUS_vs_COC_ECM_AgeAdjusted.csv
│   ├── Verified_Paired_Statistics_1p25Fold/
│   │   ├── Control_ALL_308_Genes_Paired_Statistics_1p25Fold.csv
│   │   ├── COC_ALL_308_Genes_Paired_Statistics_1p25Fold.csv
│   │   └── LNG-IUS_ALL_308_Genes_Paired_Statistics_1p25Fold.csv
│   └── README.md
├── Validation/
│   ├── paths.py                      # Input paths and quality checks
│   └── validate_results.py           # Numerical comparison with reference CSVs
└── Documentation/
    └── Expected_Outputs.md            # Manuscript figure and table mapping
```

### Folders generated during execution

These folders are created locally when the analysis runs and are excluded from version control:

```text
Group_7_BMEN_600/
├── Raw_Data/                         # Extracted GEO source files
├── Generated_Results/                # Cleaned data, intermediate expression tables,
│                                     # statistical results and execution outputs
└── Figures/                          # Regenerated manuscript figures
```

The aggregate reference files are retained separately from regenerated results and must not be overwritten. Participant-level intermediate files and executed notebook outputs should not be committed. Notebook 05 is supplementary; Notebook 01 generates the age-adjusted expression inputs used in the primary analyses.

## Expected results

All three contraceptive comparisons use the absolute log2 effect-size cutoff >0.58496 and FDR ≤0.05. Cross-tissue analyses use a common reference age of 27.43 years, retaining gene-specific age coefficients, paired t-tests and TOST with ±log2(1.25) equivalence bounds. BH correction is applied across the 308 genes within each group for each test. The corrected paired results are 0, 31 and 6 equivalent genes, and 44, 83 and 122 significantly different genes for Control, COC and LNG-IUS, respectively. Figure and table sources are listed in [Documentation/Expected_Outputs.md](Documentation/Expected_Outputs.md).

The complete computational workflow was independently reproduced in Google Colab using a fresh clone of the GitHub repository and the execution instructions provided above. All nine analysis notebooks executed successfully through `run_analysis.py`. The six limma comparison tables and three paired-statistics tables were numerically validated against the supplied aggregate reference files, reproducing the reported differential expression and cross-tissue equivalence results. The combined Figure 5 was also visually reviewed following the final label-spacing adjustments.
