#!/usr/bin/env python3
CONSONANTS = ["p", "t", "k", "q", "m", "n", "ŋ", "s", "h", "r", "l", "j"]
VOWELS = ["a", "e", "i", "u"] 
CODAS = ["", "n", "ŋ"]

BANNED_CLUSTERS=["ŋn", "nŋ", "tn", "pn", "pŋ", "ms", "kŋ", "kh", "kp", "kq", "kn", "kr", "kl", "qp", "qt", "qk", "qn", "qŋ", "mt", "mk", "mŋ", "ml", "np", "nl", "sn", "sŋ", "hŋ", "rŋ", "lŋ", "lr", "jp", "jt", "jk","jq","jm", "jn", "jŋ","js","jh","jr","jl"  ]

GLOSSES = ["water", "stone", "fire", "walk", "see", "annoyance", "petulance", "pedantry", "obtuseness", "greed", "gluttony", "lust", "despair","wrath", "vanity", "pride", "rain", "purple"]

import random
import os

word_count = 20

def syllable():
    return random.choice(CONSONANTS) + random.choice(VOWELS) + random.choice(CODAS)

def word(syllable_count):
    result = ""
    for _ in range(syllable_count):
        candidate = syllable()
        while result != "" and result[-1] + candidate[0] in BANNED_CLUSTERS:
            candidate = syllable()
        result = result + candidate
    return result


def unique_words(word_count):
    words = []
    while len(words) < word_count:
        temp = word(random.randint(1, 3))
        if temp not in words:
            words.append(temp)
    return words

def fill_lexicon(lexicon):
    for gloss in GLOSSES:
        if gloss not in lexicon.values():
            lexicon[new_word(lexicon)] = gloss
    return lexicon


def save_lexicon(lexicon, filename):
    with open(filename, "w", encoding="utf-8") as file:
        for headword, gloss in lexicon.items():
            file.write(headword + "\t" + gloss + "\n")

def load_lexicon(filename):
    lexicon = {}
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            headword, gloss = line.strip().split("\t")
            lexicon[headword] = gloss
    return lexicon


def wholegloss():
    for headword, gloss in lex.items():
        print (headword, "=", gloss)


def lookup():
    query = input("Word: ")
    if query in lex:
        print(lex[query])
    elif query in lex.values():
        for headword, gloss in lex.items():
            if gloss == query:
                print(headword)
    else: print("Not found in lexicon.")

def new_word(lexicon):
    candidate = word(random.randint(1, 3))
    while candidate in lexicon:
        candidate = word(random.randint(1, 3))
    return candidate

def add_word():
    newgloss = input("English gloss? ")
    if newgloss in lex.values():
        print("That's already in the lexicon!")
    else:
        headword = new_word(lex)
        lex[headword] = newgloss
        save_lexicon(lex, FILENAME)
        print(headword, "=", newgloss)

FILENAME = "thothite.tsv"

if os.path.exists(FILENAME):
    lex = load_lexicon(FILENAME)

else:
    lex = {}

lex = fill_lexicon(lex)
save_lexicon(lex, FILENAME)

choice = input("(L)ookup or (A)dd? ").upper()

if choice == "L":
    lookup()
elif choice == "A":
    add_word()
else:
    print("Unknown command.")

