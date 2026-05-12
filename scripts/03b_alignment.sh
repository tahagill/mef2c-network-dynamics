#!/bin/bash

# ==============================================================================
# Phase 3b: Sequence Alignment & Post-processing
# Description: Bowtie2 alignment, SAM to BAM conversion, sorting, indexing,
#              and Picard deduplication. Tailored for CUT&RUN data.
# ==============================================================================

PROC_DIR="../data/processed/trimmed"
ALN_DIR="../data/processed/aligned"
REF_IDX="../data/reference/mm10/mm10"
LOG_DIR="../qc_reports/alignment"

mkdir -p $ALN_DIR
mkdir -p $LOG_DIR

echo "Starting Phase 3: Alignment for CUT&RUN..."

# Iterate through trimmed Read 1 files
for R1 in $PROC_DIR/*_1_val_1.fq.gz; do
    if [[ ! -f "$R1" ]]; then
        echo "No trimmed files found. Check Phase 2."
        break
    fi

    # Extract base name to match files (e.g. SRR35220282)
    BASENAME=$(basename $R1 _1_val_1.fq.gz)
    R2="${PROC_DIR}/${BASENAME}_2_val_2.fq.gz"
    
    echo "==========================================="
    echo "Aligning $BASENAME to mm10..."
    
    # 1. Bowtie2 Alignment (CUT&RUN Specific Parameters)
    # --local --very-sensitive-local: recommended for CUT&RUN to handle diverse fragment sizes and slight adapter presence
    # --no-mixed --no-discordant: forces paired-end nature, suppresses singleton alignments
    # -I 10 -X 700: Fragment size constraints (CUT&RUN footprints TF/Histones <700bp)
    bowtie2 --local --very-sensitive-local --no-mixed --no-discordant --phred33 \
            -I 10 -X 700 \
            -p 8 \
            -x $REF_IDX \
            -1 $R1 -2 $R2 \
            -S $ALN_DIR/${BASENAME}.sam \
            2> $LOG_DIR/${BASENAME}_bowtie2.log

    echo "Converting, sorting, and indexing $BASENAME..."
    
    # 2. Convert SAM to BAM, Sort directly
    samtools view -bS -@ 8 $ALN_DIR/${BASENAME}.sam | \
    samtools sort -@ 8 -o $ALN_DIR/${BASENAME}_sorted.bam
    
    # 3. Index the sorted BAM
    samtools index $ALN_DIR/${BASENAME}_sorted.bam
    
    # Clean up massive intermediate SAM file to save disk space
    rm $ALN_DIR/${BASENAME}.sam

    echo "$BASENAME alignment complete! Log saved to $LOG_DIR"
done

echo "Phase 3: CUT&RUN Alignment complete!"