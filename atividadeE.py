#!/usr/bin/env python
#-*- coding:latin1 -*-

def inverter_palavras(frase):
    palavras = frase.split()
    nova_frase = ' '.join(palavra[::-1] for palavra in palavras)
    return nova_frase

frase = "Hello world again"
resultado = inverter_palavras(frase)
print(resultado)