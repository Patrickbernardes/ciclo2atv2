#!/usr/bin/env python
#-*- coding:latin1 -*-

def e_primo(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

for num in range(1, 101):
    if e_primo(num):
        print(f"{num} é primo")