# Módulo 14 · Perceptrón, Adaline y perceptrón multicapa · Material adicional. Autor: Ignacio David Vázquez Pérez. Véase CREDITOS.md.
# -*- coding: utf-8 -*-
"""
Created on Mon Aug 19 21:11:02 2019
"""
import numpy as np    #Se importa la librería numpy que ofrece funciones matemáticas y manejo de vectores y matrices, entre otras.
def sigmoid(x):       #Se define una función de activación para la neurona   
    return 1/(1+np.exp(-x))
def sigmoid_derivative(x): #Se crea una función de cálculo de la derivada de la sigmoide para la retropropagación.
    return x*(1-x)
#Se crea la dupla entrada-salida que se utilizará en el ejercicio.
training_inputs= np.array([[0,0,1],[1,1,1],[1,0,1],[0,1,1]])  #Se crea la matríz de valores de entrada linealmente clasificable
#training_inputs= np.array([[0,0,1],[0,1,1],[1,0,1],[1,1,1]])  #XOR no es linealmente clasificable.

training_outputs= np.array([[0,1,1,0]]).T #Se crea la matriz de salida. Se utiliza la versión Transpuesta para vector columna.
np.random.seed(1) # Este parámetro permitirá crear valores aleatorios en base a una semilla. Si se usa la misma semilla, los valores serán fijos.

synaptic_weights=2*np.random.random((3,1))-1 #Se crea en vector de pesos de la neurona con valores aleatorios.

print('Random starting synaptic weights:')
print(synaptic_weights)

for iteration in range(10000):     #El algoritmo de entrenamiento se ejecuta por el total de iteraciones
    input_layer=training_inputs
    outputs= sigmoid(np.dot(input_layer, synaptic_weights))   #Se realiza la multiplicación punto por punto de la entrada y los pesos.
    error= training_outputs-outputs
    adjustments=error*sigmoid_derivative(outputs)
    synaptic_weights +=np.dot(input_layer.T, adjustments)

print('Synaptic weights after training')
print(synaptic_weights)
print ('Output after training:')
print (outputs)
