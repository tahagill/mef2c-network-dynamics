#!/bin/bash

# ==============================================================================
# Phase 3c: Deduplication and QC
# Description: Uses SAMtools to remove PCR duplicates from aligned reads.
# ==============================================================================

ALN_DIR="../data/processed/aligned"
DEDUP_DIR="../data/processed/dedup"
LOG_DIR="../qc_reports/dedup"

mkdir -p $DEDUP_DIR
mkdir -p $LOG_DIR

echo "Starting Deduplication with SAMtools..."

for BAM in $ALN_DIR/*_sorted.bam; do
    if [[ ! -f "$BAM" ]]; then
        echo "No BAM files found!"
        break
    fi

    BASENAME=$(basename $BAM _sorted.bam)
    
    echo "Processing $BASENAME..."
    
    samtools collate -O -u -@ 8 $BAM | \
    samtools fixmate -m -u -@ 8 - - | \
    samtools sort -u -@ 8 - | \
    samtools markdup -r -s -f $LOG_DIR/${BASENAME}_dup_metrics.txt -@ 8 - $DEDUP_DIR/${BASENAME}_dedup.bam
        
    samtools index -@ 8 $DEDUP_DIR/${BASENAME}_dedup.bam
    
    echo "$BASENAME deduplication complete."
done

echo "Deduplication Phase complete!"
