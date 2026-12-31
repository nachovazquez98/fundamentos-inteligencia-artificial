# Módulo 14 · Perceptrón, Adaline y perceptrón multicapa · Material adicional. Autor: Ignacio David Vázquez Pérez. Véase CREDITOS.md.
# -*- coding: utf-8 -*-
"""
Created on Mon Jun  3 13:29:10 2019
"""
from sklearn.preprocessing import MinMaxScaler
import pandas as pd
import numpy as np
import keras
from keras.models import Sequential
from keras.layers import Dense
from keras.optimizers import Adam
from keras.metrics import categorical_crossentropy
#Seleccionar los datos
train_samples=np.array(pd.read_excel('MLP_all.xlsx','Sheet1')).T #entradas de entrenamiento
scaler=MinMaxScaler(feature_range=(0,1))#normalizacion de los datos
scaled_train_samples=scaler.fit_transform((train_samples))
train_labels=np.array([1,0,1,1,0,1,0,1,0,1,0,1,0,1,1,0,1,0,0,1])  #salidas de entrenamiento
#Crear el MLP
model=Sequential([Dense(12,input_dim=12,activation="relu"),Dense(12,activation="sigmoid"),Dense(2,activation="softmax")]) #3 layers: 16 neurons, 32 neurons, 2 neuron (cross_no cross)
#Configurar el entrenamiento del MLP
model.compile(Adam(lr=0.001),loss="sparse_categorical_crossentropy",metrics=["accuracy"]) #Adam optimizer is a backprop optimizer for keras
#Entrenmiento de la red y prueba (si se usa validation set)
model.fit(scaled_train_samples, train_labels, validation_split=0.1, batch_size=10, epochs=1500, shuffle=True, verbose=2) #validation set = 10% de los datos, también se puede usar un set externo usando en lugar de validation split: valid_set=[(sample, label),(sample, label)...(sample, label)]
