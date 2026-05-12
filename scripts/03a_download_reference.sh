#!/bin/bash

# ==============================================================================
# Phase 3a: Reference Genome Setup
# Description: Downloads pre-built Bowtie2 index for mm10 (Mouse)
# ==============================================================================

REF_DIR="../data/reference/mm10"
mkdir -p $REF_DIR
cd $REF_DIR

echo "Downloading pre-built Bowtie2 mm10 index..."
# Downloading from official AWS genome index repository
wget https://genome-idx.s3.amazonaws.com/bt/mm10.zip

echo "Extracting index..."
unzip mm10.zip
rm mm10.zip

echo "Reference genome setup complete!"