"""CSC108H1: Assignment 3: Poetry Form Checker

Copyright and Usage Information:
This code is provided solely for the personal and private use of students
taking the course CSC108 at the University of Toronto. Copying for purposes
other than this use is expressly prohibited. All forms of distribution of
this code, whether as given or with any changes, are expressly prohibited.

All of the files in this folder are:
Copyright (c) 2024 the University of Toronto CSC108 Teaching Team.
"""

import pytest
import poetry_functions


def test_get_last_syllable_empty():
    """Test get_last_syllable on an empty tuple."""

    actual = poetry_functions.get_last_syllable(())
    expected = ()
    assert actual == expected, 'Expected an empty tuple'


# Place your test definitions after this line.
def test_get_last_syllable_no_vowel():
    """Test get_last_syllable on a tuple without vowel phonemes."""
    
    actual = poetry_functions.get_last_syllable(('F', 'X', 'BH'))
    expected = ()
    assert actual == expected, 'Expected an empty tuple'

def test_get_last_syllable_with_vowel():
    """Test get_last_syllable on a tuple with a vowel phoneme."""
    
    actual = poetry_functions.get_last_syllable(('AE1', 'B', 'S', 
                                                 'IH0', 'N', 'TH'))
    expected = ('IH0', 'N', 'TH')
    assert actual == expected, 'Expected the last syllable with the last vowel'
   
def test_get_last_syllable_single_vowel():
    """Test get_last_syllable on a tuple with a single vowel phoneme."""

    actual = poetry_functions.get_last_syllable(('IH0',))
    expected = ('IH0',)
    assert actual == expected, 'Expected a single vowel syllable'


# Place your unit test definitions before this line.
if __name__ == '__main__':
    pytest.main(['test_get_last_syllable.py'])
