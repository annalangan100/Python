#!/usr/bin/env python3

def move_vow(s):
    vowels = "aeiouAEIOU"
    vowels_part = ''.join([ch for ch in s if ch in vowels])
    consonants_part = ''.join([ch for ch in s if ch not in vowels])
    return vowels_part + consonants_part
print(move_vow('This is DCU!'))
