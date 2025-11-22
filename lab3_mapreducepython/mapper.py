#!/usr/bin/env python
import sys

# lecture ligne par ligne depuis STDIN
for line in sys.stdin:
    line = line.strip()  # enlever les espaces
    words = line.split()  # découper la ligne en mots
    for word in words:
        # sortie clé/valeur : mot\t1
        print('%s\t%s' % (word, 1))
