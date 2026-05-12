#!/bin/bash
# Phase 2: Peak Annotation via Bedtools
# Matches MACS3 narrowPeaks against hg38 promoters

RESULTS_DIR="../results/macs_peaks"
PROMOTERS="../data/reference/hg38_annotation/hg38_promoters.bed"
ANNOT_DIR="../results/annotated_genes"

mkdir -p $ANNOT_DIR

echo "Starting Peak Annotation using bedtools..."

for PEAK in $RESULTS_DIR/*.narrowPeak; do
    BASENAME=$(basename $PEAK .narrowPeak)
    echo "Annotating $BASENAME..."
    
    # Run bedtools intersect
    # -a is our peaks, -b is the promoters
    # -wa -wb outputs both the peak and the promoter info
    # We then use awk to extract the 10th column (which is the gene_name from promoters.bed)
    # Then sort -u to get a unique list of targeted genes
    bedtools intersect -a $PEAK -b $PROMOTERS -wa -wb | awk -F'\t' '{print $14}' | sort -u > $ANNOT_DIR/${BASENAME}_target_genes.txt
    
    GENE_COUNT=$(wc -l < $ANNOT_DIR/${BASENAME}_target_genes.txt)
    echo " -> Found $GENE_COUNT unique target genes in $BASENAME"
done

echo "Annotation complete! Gene lists saved in $ANNOT_DIR"
