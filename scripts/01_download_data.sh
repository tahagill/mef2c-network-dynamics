#!/bin/bash

# ==============================================================================
# Phase 1: Data Acquisition Script
# Description: Downloads all raw FASTQ files from NCBI SRA for the PU.1 project.
# ==============================================================================

RAW_DATA_DIR="../data/raw"
mkdir -p $RAW_DATA_DIR
cd $RAW_DATA_DIR

echo "Starting Phase 1: Full Data Acquisition..."

# 1. Dataset A: GSE231402 (CUT&RUN PU.1 and IRF8 binding)
# Full list: SRR35220282 to SRR35220292 (11 samples)
for SRR in SRR35220282 SRR35220283 SRR35220284 SRR35220285 SRR35220286 SRR35220287 SRR35220288 SRR35220289 SRR35220290 SRR35220291 SRR35220292; do
    echo "Processing $SRR..."
    
    # 0. Check if this sample is already fully processed
    if [ -f "${SRR}_1.fastq.gz" ] && [ -f "${SRR}_2.fastq.gz" ]; then
        echo "Files for $SRR already fully downloaded and compressed. Skipping..."
        continue
    fi

    # Clean up any partial uncompressed FASTQ or lock files from an interrupted run
    rm -rf "${SRR}" "${SRR}"*.fastq "${SRR}"*.fastq.gz* "${SRR}.sra.lock"
    
    # 1. Download the compressed SRA file
    prefetch $SRR
    
    # 2. Extract to FASTQ:
    # -f: force overwrite if partials exist
    # --split-3: extracts paired reads properly
    # --skip-technical: prevents downloading technical reads/adapters
    # -e 8: multithreading
    fasterq-dump -f --split-3 --skip-technical -e 8 -O . "$SRR"
    
    # 3. Compress the resulting FASTQ files immediately to save massive disk space
    echo "Compressing $SRR FASTQ files..."
    gzip ${SRR}*.fastq
    
    # 4. Clean up the prefetched raw SRA directory/file
    rm -rf $SRR
    
    echo "$SRR finished successfully!"
done

echo "Phase 1: Downloading complete!"
