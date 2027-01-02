Problem Description

Given an array containing n distinct numbers in the range [0, n], find the one number that is missing from the array.

Approach

I used a simple nested-loop approach to solve this problem.

First, find the length of the given array.

Use a for loop to check every number from 0 to n.

Use another loop to search for that number in the array.

Use an if-else condition to check whether the number exists.

If the number is not found, return it as the missing number.
