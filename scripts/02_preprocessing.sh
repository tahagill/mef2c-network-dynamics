#!/bin/bash

# ==============================================================================
# Phase 2: Preprocessing Script
# Description: Quality control (FastQC) and adapter trimming (Trim Galore!)
# ==============================================================================

RAW_DIR="../data/raw"
PROC_DIR="../data/processed/trimmed"
QC_DIR="../qc_reports"

# Create necessary directories
mkdir -p $PROC_DIR
mkdir -p $QC_DIR/pre_trim
mkdir -p $QC_DIR/post_trim

echo "Starting Phase 2: Preprocessing..."

# Loop through all Read 1 files in the raw data directory
for R1 in $RAW_DIR/*_1.fastq.gz; do
    # Check if files exist to avoid errors if the directory is empty
    if [[ ! -f "$R1" ]]; then
        echo "No FASTQ files found yet. Waiting for Phase 1 to finish."
        break
    fi

    # Extract base name (e.g., SRR35220282)
    BASENAME=$(basename $R1 _1.fastq.gz)
    R2="${RAW_DIR}/${BASENAME}_2.fastq.gz"

    # Only proceed if we have both paired files
    if [[ -f "$R2" ]]; then
        echo "==========================================="
        echo "Processing $BASENAME..."
        echo "==========================================="

        # 1. Initial FastQC
        echo "Running initial FastQC..."
        fastqc -t 4 -q $R1 $R2 -o $QC_DIR/pre_trim/

        # 2. Trim Galore (Trimming + Post-trim FastQC)
        # --paired: paired-end data
        # --quality 20: trim low-quality ends (Phred score < 20)
        # --length 20: discard reads shorter than 20bp after trimming
        # --cores 4: multithreading
        echo "Running TrimGalore..."
        trim_galore --paired \
                    --quality 20 \
                    --length 20 \
                    --cores 4 \
                    --fastqc_args "-t 4 -o $QC_DIR/post_trim/" \
                    --output_dir $PROC_DIR \
                    $R1 $R2

        echo "$BASENAME preprocessing complete!"
    else
        echo "Warning: Paired read $R2 not found. Skipping $BASENAME."
    fi
done

echo "Phase 2: Preprocessing complete!"
