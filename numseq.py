"""
PROBLEM:
set of rules.
A mathematical sequence is a list of numbers that have some pattern. In this program, you will generate two or more sequences based on a
You will also be given 4 pieces of information:
• kinds: a string of 2 to 5 characters that identifies the sequences that are to be compared.
•n: an integer that identifies how the numbers change from one term to the next for each sequence. For every sequence, the value of In/ will be greater than 1.
• terms: a positive integer for how many total numbers should be in each sequence.
• start: an integer used to start each sequence.
Your task is to generate the number of terms specified by terms for each sequence.
Find the sum of the numbers in each sequence that are either even or whose absolute value is prime. Even numbers are divisible by 2 with a remainder of O, and prime numbers have exactly 2 factors, 1 and itself. For example, -17 is included in the sum because 17 is a prime number.
Output a string identifying the sequence with the largest sum, a single space, and that sum. If there is a tie, choose the sequence that comes first in the input string.
The sequences are defined as follows:
• Arithmetic (A) sequences begin with the value of start and add the same value of n to get each new term. »Example: with n=4, terms=7, start=5, the sequence is 5, 9, 13, 17, 21, 25, 29.
• Geometric (G) sequences begin with the value of start and multiply by the same value of In| to get each new term if n is greater than 1 and divide by the same value of In| each time if n is less than -1.
We guarantee that all terms will be evenly divisible by this value. Example: with n=-2, terms=5, start=256, the sequence is 256, 128, 64,
32, 16.
• Fibonacci (F) sequences begin with the value of start and get the second term by adding n to the first term.
Each new term is found by adding the 2 previous terms. »Example: with n=7, terms=6, start=4, the sequence is 4, 11, 15, 26, 41, 67.
• Triangular (T) sequences begin with the value of start and get the second term by adding n to the previous term.
 For each new term, increase the value of n by 1 if n> 1 and decrease the value of n by 1 if n< -1. Example: with n=-3, terms=6, start=2, the sequence is 2, -1, -5, -10, -16, -23.
• Collatz (C) sequences will always have a value of start that is a positive odd integer as its first term.
 Find each new term by dividing the previous term by 2 if it is an even number and multiplying the previous term by 3 and adding n otherwise. •Example: with n=-5, terms=6, start=9, the sequence is 9, 22, 11, 28, 14, 7.
"""

# !/bin/python3

import math
import os
import random
import re
import sys


#
# Complete the 'compareSums' function below.
#
# The function is expected to return a STRING.
# The function accepts following parameters:
#  1. STRING kinds
#  2. INTEGER n
#  3. INTEGER terms
#  4. INTEGER start
#
def arith(n, terms, start):
    # this is ez part it just add n to start                                 make it run for terms times
    ans = [start]
    for i in range(terms - 1):
        added = n + ans[-1]
        ans.append(added)
    # return call doasum
    return doasum(ans)


def geo(n, terms, start):
    # multiply by n if n is positive and divide by abs(n) if n is negative start at start   do it for terms timess
    ans = [start]
    for i in range(terms - 1):
        if n > 1:
            multi = n * ans[-1]
            ans.append(multi)
        else:
            div = ans[-1] // n
            ans.append(div)
    # return call doasum
    return doasum(ans)


def fib(n, terms, start):
    # start; add n to start so you can get going then after u add, add w/ the last num      do it for terms times
    ans = [start, n + start]
    for i in range(terms - 2):
        fibbed = ans[-1] + ans[-2]
        ans.append(fibbed)
    # return call doasum
    return doasum(ans)


def tri(n, terms, start):
    # start and n + start and for 3rd term n+1 (or minus if n <-1)                      do it for terms times
    ans = [start, n + start]
    for i in range(terms - 2):
        if n > 1:
            n += 1
        else:
            n -= 1
        # return call doasum
        trin = n + ans[-1]
        ans.append(trin)
    return doasum(ans)


def col(n, terms, start):
    # start; if n % 2 = 0 divide by 2 if n % 2 != 0  times 3 and add n          do it for terms times
    ans = [start, start * 3 + n]
    for i in range(terms - 2):
        if ans[-1] % 2 == 0:
            coal = ans[-1] // 2
        else:
            coal = ans[-1] * 3 + n
        ans.append(coal)
    # return call doasum
    return doasum(ans)


def is_prime(x):
    if x < 2:
        return False
    import math
    for i in range(2, math.isqrt(x)+1):
        if x % i == 0:
            return False
    return True


def doasum(seq):
    # return the sum of the numbers in each sequence that are either even or whose absolute value is prime
    htam = 0
    for x in seq:
        if x % 2 == 0:
            htam += x
        elif is_prime(abs(x)):
            htam += x
    return htam


def compareSums(kinds, n, terms, start):
    # step 1
    cont = []
    for c in kinds:
        if c == 'A':
            ans = 'A', arith(n, terms, start)
        elif c == 'G':
            ans = 'G', geo(n, terms, start)
        elif c == 'F':
            ans = 'F', fib(n, terms, start)
        elif c == 'T':
            ans = 'T', tri(n, terms, start)
        else:
            ans = 'C', col(n, terms, start)
        cont.append(ans)
    numsonly = [e[1] for e in cont]
    maxelem = max(numsonly)
    for e in cont:
        if e[1] == maxelem:
            return e[0] + ' ' + str(e[1])

    #       append ans into cont
    # else if G,F,T,C blah blah
    #
    # Write your code here


if __name__ == '__main__':
    kinds = 'AGFTC'

    n = 3

    terms = 8

    start = 1

    result = compareSums(kinds, n, terms, start)
    print(result)
