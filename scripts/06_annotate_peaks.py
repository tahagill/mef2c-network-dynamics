import re

print("Parsing GENCODE GTF to extract protein-coding promoters...")
gtf_path = "../data/reference/hg38_annotation/gencode.v44.basic.annotation.gtf"
bed_path = "../data/reference/hg38_annotation/hg38_promoters.bed"

with open(gtf_path, "r") as infile, open(bed_path, "w") as outfile:
    for line in infile:
        if line.startswith("#"):
            continue
        parts = line.strip().split("\t")
        if parts[2] == "transcript":
            # Extract attributes
            attr_string = parts[8]
            
            # Filter for protein coding to reduce noise
            if 'transcript_type "protein_coding"' not in attr_string and 'gene_type "protein_coding"' not in attr_string:
                continue
                
            gene_name_match = re.search(r'gene_name "(.*?)";', attr_string)
            if not gene_name_match:
                continue
            gene_name = gene_name_match.group(1)
            
            chrom = parts[0]
            start = int(parts[3])
            end = int(parts[4])
            strand = parts[6]
            
            # Promoter definition: TSS - 3000 to TSS + 1000
            if strand == "+":
                tss = start
                promoter_start = max(0, tss - 3000)
                promoter_end = tss + 1000
            else:
                tss = end
                promoter_start = max(0, tss - 1000)
                promoter_end = tss + 3000
                
            outfile.write(f"{chrom}\t{promoter_start}\t{promoter_end}\t{gene_name}\t.\t{strand}\n")

print("Promoters saved to hg38_promoters.bed")
