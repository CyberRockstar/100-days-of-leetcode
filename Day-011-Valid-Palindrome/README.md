Problem Description
Determine whether a given string is a palindrome after converting uppercase letters to lowercase and removing all non-alphanumeric characters.

Approach
Initialize two pointers at the beginning and end of the string.
Skip characters that are not letters or numbers.
Compare both characters without considering uppercase or lowercase.
If they differ, return False.
Move both pointers towards the centre.
Return True if all comparisons match.

Python Concepts Used
While loops
If-elif-else conditions
Two-pointer technique
String methods

What I Learned
Practised the two-pointer technique and learned how to check palindromes without creating an additional string.
