# Módulo 14 · Perceptrón, Adaline y perceptrón multicapa · Material adicional. Autor: Ignacio David Vázquez Pérez. Véase CREDITOS.md.
# -*- coding: utf-8 -*-
"""
Created on Sat Aug 24 12:53:38 2019
"""
import numpy as np
b=np.random.random()
c=np.random.randn((1))
d=np.random.random((3,3))
a= np.ones(10)
M=np.ones((3,3))
N=M*d
K=np.matmul(M,d)
O=np.dot(M,d)


