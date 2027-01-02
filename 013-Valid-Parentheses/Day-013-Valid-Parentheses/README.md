Day 13 - Valid Parentheses
Difficulty: Easy
LeetCode Problem: 20

Problem Description
Given a string containing brackets (), {}, and [], determine whether the brackets are valid.
A valid string must have matching opening and closing brackets in the correct order.

Approach

Create an empty stack.
Traverse each character in the string.
If it is an opening bracket, push it into the stack.
If it is a closing bracket, check the last opening bracket.
If the brackets do not match, return False.
Finally, check whether the stack is empty.

Concepts Used
Stack
Lists
For Loop
If-Else Conditions
