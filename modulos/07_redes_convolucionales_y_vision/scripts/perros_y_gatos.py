# Módulo 16 · Aprendizaje profundo y visión por computadora · Material adicional. Autor: Ignacio David Vázquez Pérez. Véase CREDITOS.md.
# -*- coding: utf-8 -*-
"""
Created on Mon Sep  9 18:23:32 2019
"""
#Se importan las libreroas necesarias
import numpy as np
import tensorflow as tf
from tensorflow.keras.datasets import cifar10
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, Activation, Flatten, Conv2D, MaxPooling2D
from tensorflow.keras.callbacks import TensorBoard
import pickle
import time

#Se graba la arquitectura utilizada con estampa de tiempo
NAME="Cats-vs-dogs-cnn-64x2-{}".format(int(time.time()))
#Se genera un archivo con la arquitectura de la red previamente nombrada 
tensorboard= TensorBoard(log_dir='logs\{}'.format(NAME))

#Se cargan los datos previamente generados.

pickle_in = open("X.pickle","rb")
X= pickle.load(pickle_in)

pickle_in = open("y.pickle","rb")
y= pickle.load(pickle_in)

pickle_in = open("X_test.pickle","rb")
X_test= pickle.load(pickle_in)

pickle_in = open("y_test.pickle","rb")
y_test= pickle.load(pickle_in)

#Se normalizan los datos
X=X/255.0
X_test=X_test/255.0

DENSE_LAYER=64

#Se crea una red FF
model= Sequential();
#Al modelo le creamos una capa convolutiva de dimensión=2, 64 filtros de 3x3, función de activación ReLU y max pooling de 2x2
model.add(Conv2D(DENSE_LAYER,(3,3),input_shape=X.shape[1:]))#input_shape indica el tama;o de la imagen en pixeles
model.add(Activation("relu"))                                   #strides=(a,b) indican el desplazamiento en x,y respectivamente
model.add(MaxPooling2D(pool_size=(2,2)))
#Segunda capa convolutiva
model.add(Conv2D(DENSE_LAYER,(3,3)))
model.add(Activation("relu"))
model.add(MaxPooling2D(pool_size=(2,2)))

#Se agrega el MLP de 64 neuronas con función de activación sigmoidal y salida binaria
model.add(Flatten())
model.add(Dense(DENSE_LAYER)) 
model.add(Activation("relu"))

model.add(Dense(1))
model.add(Activation('sigmoid'))

#Se configuran los parámetros del entrenamiento
model.compile(loss="binary_crossentropy",optimizer="adam", metrics=['accuracy'])
model.fit(X, y, batch_size=32, epochs=3, validation_split=0.3,callbacks=[tensorboard])

#Se prueba la funcionalidad con datos nuevos
score=model.predict(X_test)

#Se imprimen las predicciones y las clasificaciones conocidas
print(np.round(score).T,y_test)

#Se evalua la precisión real del modelo
hits=0
fails=0
for x in range(len(y_test)):
    if np.round(score[x])==y_test[x]:
        hits+=1
    else:
        fails+=1
print("hits=",hits,"failures=",fails, "real acc=",hits/len(y_test))

#Abrir un anaconda cmd en el directorio raiz y ejecutar tensorboard --logdir=logs\ y copiar la URL que aparece y abrir en Chrome
