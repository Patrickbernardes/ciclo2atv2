#!/usr/bin/env python
#-*- coding:latin1 -*-

import math

a = int(input("Digite o valor de a: "))
b = int(input("Digite o valor de b: "))
c = int(input("Digite o valor de c: "))

maior = max(a, b, c)

lados = [a, b, c]
lados.remove(maior)
soma_outros = sum(lados)


if maior < soma_outros:

    s = (a + b + c) / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    print(f"Os valores formam um triângulo. Área = {area:.2f}")
else:
    print(f"Os valores {a}, {b}, {c} não formam um triângulo.")