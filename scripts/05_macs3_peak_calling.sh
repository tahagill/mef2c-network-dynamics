#!/bin/bash

# ==============================================================================
# Phase 4: Peak Calling (MACS3)
# Description: Calling peaks for MEF2C ChIP-seq vs Input (Human GRCh38).
#              Enforces strict BAMPE (paired-end) geometry.
# ==============================================================================

# Use absolute paths
PROJECT_DIR="/home/yabanci/Desktop/sysbio_project"
DEDUP_DIR="${PROJECT_DIR}/data/processed/dedup"
RESULTS_DIR="${PROJECT_DIR}/results/macs_peaks"

mkdir -p $RESULTS_DIR

echo "Starting Phase 4: Peak Calling with MACS3..."
echo "Note: Using Human (-g hs) and strictly paired-end mode (-f BAMPE)"

# Define our precise pairings based on NCBI metadata

# Pair 1: Control (D4N)
echo "Calling peaks for Control_D4N..."
macs3 callpeak -t $DEDUP_DIR/SRR35220290_dedup.bam \
               -c $DEDUP_DIR/SRR35220291_dedup.bam \
               -f BAMPE -g hs -n Control_D4N -q 0.05 \
               --outdir $RESULTS_DIR 2> $RESULTS_DIR/Control_D4N_macs3.log &

# Pair 2: Control (42N) - Using D4N Input (291) as background 
echo "Calling peaks for Control_42N..."
macs3 callpeak -t $DEDUP_DIR/SRR35220292_dedup.bam \
               -c $DEDUP_DIR/SRR35220291_dedup.bam \
               -f BAMPE -g hs -n Control_42N -q 0.05 \
               --outdir $RESULTS_DIR 2> $RESULTS_DIR/Control_42N_macs3.log &

# Pair 3: HET (2H11)
echo "Calling peaks for HET_2H11..."
macs3 callpeak -t $DEDUP_DIR/SRR35220286_dedup.bam \
               -c $DEDUP_DIR/SRR35220287_dedup.bam \
               -f BAMPE -g hs -n HET_2H11 -q 0.05 \
               --outdir $RESULTS_DIR 2> $RESULTS_DIR/HET_2H11_macs3.log &

# Pair 4: HET (237)
echo "Calling peaks for HET_237..."
macs3 callpeak -t $DEDUP_DIR/SRR35220288_dedup.bam \
               -c $DEDUP_DIR/SRR35220289_dedup.bam \
               -f BAMPE -g hs -n HET_237 -q 0.05 \
               --outdir $RESULTS_DIR 2> $RESULTS_DIR/HET_237_macs3.log &

# Pair 5: KO (1F37)
echo "Calling peaks for KO_1F37..."
macs3 callpeak -t $DEDUP_DIR/SRR35220284_dedup.bam \
               -c $DEDUP_DIR/SRR35220285_dedup.bam \
               -f BAMPE -g hs -n KO_1F37 -q 0.05 \
               --outdir $RESULTS_DIR 2> $RESULTS_DIR/KO_1F37_macs3.log &

wait
echo "Peak calling complete! Results saved to $RESULTS_DIR"
