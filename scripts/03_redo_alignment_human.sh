#!/bin/bash

# ==============================================================================
# Phase 3 (Redo): Human Reference Download & Alignment
# Description: Cleans up old failed mouse alignments, downloads the human 
#              GRCh38 reference index, and runs the alignment.
# ==============================================================================

REF_DIR="../data/reference/hg38"
PROC_DIR="../data/processed/trimmed"
ALN_DIR="../data/processed/aligned"
LOG_DIR="../qc_reports/alignment"

mkdir -p $REF_DIR
mkdir -p $ALN_DIR
mkdir -p $LOG_DIR

echo "Cleaning up failed mm10 alignments..."
rm -f $ALN_DIR/*.bam $ALN_DIR/*.sam $LOG_DIR/*_bowtie2.log

echo "Downloading pre-built Bowtie2 GRCh38 (Human) index..."
cd $REF_DIR
if [ ! -f "GRCh38_noalt_as.1.bt2" ]; then
    wget https://genome-idx.s3.amazonaws.com/bt/GRCh38_noalt_as.zip
    unzip GRCh38_noalt_as.zip
    rm GRCh38_noalt_as.zip
fi
cd ../../../scripts

REF_IDX="../data/reference/hg38/GRCh38_noalt_as/GRCh38_noalt_as"

echo "Starting Alignment to Human GRCh38..."

# Iterate through trimmed Read 1 files
for R1 in $PROC_DIR/*_1_val_1.fq.gz; do
    if [[ ! -f "$R1" ]]; then
        echo "No trimmed files found!"
        break
    fi

    # Extract base name 
    BASENAME=$(basename $R1 _1_val_1.fq.gz)
    R2="${PROC_DIR}/${BASENAME}_2_val_2.fq.gz"
    
    echo "==========================================="
    echo "Aligning $BASENAME to GRCh38..."
    
    # Standard ChIP-seq parameters since NCBI records indicate standard ChIP
    # Keeping it simple and robust for human paired-end data
    bowtie2 --local --very-sensitive-local --no-discordant --phred33 \
            -p 8 \
            -x $REF_IDX \
            -1 $R1 -2 $R2 \
            -S $ALN_DIR/${BASENAME}.sam \
            2> $LOG_DIR/${BASENAME}_bowtie2.log

    echo "Converting, sorting, and indexing $BASENAME..."
    
    # Convert SAM to BAM, Sort directly
    samtools view -bS -@ 8 $ALN_DIR/${BASENAME}.sam | \
    samtools sort -@ 8 -o $ALN_DIR/${BASENAME}_sorted.bam
    
    # Index the sorted BAM
    samtools index $ALN_DIR/${BASENAME}_sorted.bam
    
    # Clean up intermediate SAM
    rm $ALN_DIR/${BASENAME}.sam

    echo "$BASENAME alignment complete! Log saved to $LOG_DIR"
done

echo "Phase 3 (Redo): Human Alignment complete!"