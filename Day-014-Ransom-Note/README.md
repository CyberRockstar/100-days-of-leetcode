Problem Description
Given two strings ransomNote and magazine, return true if ransomNote can be constructed using the letters from magazine.

Approach
Create an empty dictionary.
Count each character in the magazine.
Traverse the ransomNote string.
Check whether each character is available.
Decrease its count after using it.
Return False if any character is unavailable.
Otherwise, return True.

Concepts Used
Strings
Dictionary
For Loop
If-Else Conditions
