# Thothite lexicon generator

A lexical generator for a small constructed language, Thothite, with a persistent lexicon stored in a .tsv file.

## How it works

Your paragraph on the linguistics: the inventory, syllable structure,
why banned clusters are kept as data, why ŋ is a single character.

Thothite allows syllables of CV(C), where C is a consonant and V is a vowel. Consonants are obligatory in the onset and n, ŋ are  optional in the coda.

C is one of p, t, k, q, m, n, ŋ, s, h, r, l, j, as in the International Phonetic Alphabet. j = "y" in "young" and ŋ ["eng"] = "ng" in "sing". Ŋ is used to avoid confusion with the cluster "ng", which is phonetically "ŋg" as in "finger". Using ŋ avoids having to check whether eng or the cluster "ng" is meant.

V is one of a, e, i, u = as in "ran," "bed," "bead," "mood." Note the absence of "o". Diphthongs are not allowed.

The program keeps a record of consonant clusters that cannot occur such as "ms." Such clusters are allowed in compounds, but there are no compounds yet.

The phonotactic restrictions are stored as data (BANNED_CLUSTERS) rather than written into the code, so the rules can change without touching the program. 

## Usage

    ./thothite.py

Prints the lexicon, adding words for any new glosses in GLOSSES
and saving everything to thothite.tsv.

