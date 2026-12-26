"""
LeetCode 290 : Word Pattern

Category: Hashing / String Manipulation

Approach: Bidirectional Hash Mapping

The solution uses two hash maps (Python dictionaries) to maintain a one-to-one relationship between pattern characters and words.

- `d1`: Maps pattern characters to words.
- `d2`: Maps words back to pattern characters.

Algorithm

1. Split the input sentence into individual words using `split()`.
2. Check whether the number of words matches the length of the pattern. Return `False` if they differ.
3. Iterate through the pattern while accessing the corresponding word.
4. If both the character and word are new, establish mappings in both dictionaries.
5. Otherwise, verify that the existing reverse mapping is consistent with the current character.
6. If any mapping violates the one-to-one relationship, return `False`.
7. If all mappings remain consistent, return `True`.

Complexity Analysis

Let `n` be the length of the pattern and `L` be the total length of the input sentence.

- Time Complexity: O(n + L) — Splitting the sentence takes O(L), and dictionary operations take O(1) expected time per character.
- Auxiliary Space Complexity: O(n + L) — The split word list and two dictionaries require additional storage.

Concepts Used

- Hash Maps / Dictionaries
- Bidirectional Mapping
- Bijection (One-to-One Correspondence)
- String Manipulation
- Hash-Based Lookup
"""

class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        
        st = s.split()

        if len(st) != len(pattern):
            return False

        d1 = {}
        d2 = {}
        k = 0
        is_active = True

        for ele in pattern:

            if ele not in d1 and st[k] not in d2:
                d1[ele] = st[k]
                d2[st[k]] = ele

            else:
                c = st[k]
                if c not in d2:
                    is_active = False

                elif d2[c] != ele:
                    is_active = False

            k+= 1

        return is_active