Problem Statement

Given an integer array nums, find the element that appears more than half the length of the array.

The majority element is guaranteed to exist.

Approach

I used the** Boyer-Moore Voting Algorithm** to find the majority element efficiently.

I maintained a candidate and a count. Whenever the current number matched the candidate, I increased the count. Otherwise, I decreased it.

When the count reached zero, I selected a new candidate.

Since the majority element appears more than half the time, it will be the final candidate
