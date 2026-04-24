"""CSC108H1: Assignment 3: Poetry Form Checker

Copyright and Usage Information:
This code is provided solely for the personal and private use of students
taking the course CSC108 at the University of Toronto. Copying for purposes
other than this use is expressly prohibited. All forms of distribution of
this code, whether as given or with any changes, are expressly prohibited.

All of the files in this folder are:
Copyright (c) 2024 the University of Toronto CSC108 Teaching Team.
"""

from typing import TextIO

from poetry_constants import (POETRY_FORMS_DICT, PRONUNCIATION_DICT)


# ===================== Add Your Helper Functions Here =====================


# ===================== Required Functions =================================

def read_pronunciation(pronunciation_file: TextIO) -> PRONUNCIATION_DICT:
    """Return the pronunciation dictionary formed from reading
    pronunciation_file, an open file that is in the format of the CMU
    Pronouncing Dictionary.

    >>> small_pd = open('datasets/pronunciation_dictionary_small.txt')
    >>> word_to_phonemes = read_pronunciation(small_pd)
    >>> small_pd.close()
    >>> word_to_phonemes == {'CAMPBELL': ('K', 'AE1', 'M', 'B', 'AH0', 'L'),
    ...                      'GRIES': ('G', 'R', 'AY1', 'Z'),
    ...                      'SMITH': ('S', 'M', 'IH1', 'TH')}
    True
    """
    result_dict = {}
    for line in pronunciation_file:
        line = line.strip()
        if line and not line.startswith(';'):
            parts = line.split()
            word = parts[0]
            phonemes = tuple(parts[1:])
            result_dict[word] = phonemes
    return result_dict


def read_poetry_form_descriptions(poetry_forms_file: TextIO) \
        -> POETRY_FORMS_DICT:
    """Return a dictionary of poetry form name to poetry form description for
    the poetry forms in poetry_forms_file.

    >>> small_pf = open('datasets/poetry_forms_small.txt')
    >>> name_to_description = read_poetry_form_descriptions(small_pf)
    >>> small_pf.close()
    >>> name_to_description == {
    ...     'Haiku': ((5, 7, 5), ('*', '*', '*')),
    ...     'Limerick': ((8, 8, 5, 5, 8), ('A', 'A', 'B', 'B', 'A'))}
    True
    """
    poetry_forms = {}
    lines = poetry_forms_file.readlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line:

            form_name = line
            syllable_counts = []
            rhyme_scheme = []

            i += 1
            while i < len(lines) and lines[i].strip():
                count, rhyme = lines[i].split()
                syllable_counts.append(int(count))
                rhyme_scheme.append(rhyme)
                i += 1

            poetry_forms[form_name] = (tuple(syllable_counts),
                                       tuple(rhyme_scheme))
        else:
            i += 1  # Skip blank lines

    return poetry_forms


if __name__ == '__main__':
    import doctest
    # Uncomment the line below if you prefer to test your examples with doctest
    doctest.testmod()
