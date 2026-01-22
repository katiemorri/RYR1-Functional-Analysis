#!/usr/bin/env python3

import re

input_file = "phosforus_output_000000.txt"
output_file = "pred_ptm_residues.csv"

with open(input_file, "r") as infile, open(output_file, "w") as outfile:
    for line in infile:
        line = line.strip()
        #match to residue at start of line
        match = re.match(r"^(\d+)", line)
        if match:
            num = match.group(1)
            outfile.write(num + "\n")
