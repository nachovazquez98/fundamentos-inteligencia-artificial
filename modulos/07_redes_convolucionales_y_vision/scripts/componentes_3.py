# Módulo 16 · Aprendizaje profundo y visión por computadora · Material adicional. Autor: Ignacio David Vázquez Pérez. Véase CREDITOS.md.
# -*- coding: utf-8 -*-
"""
Created on Mon Sep  9 18:23:32 2019
"""
#Se importan las librerias necesarias
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Activation, Flatten, Conv2D, MaxPooling2D
from tensorflow.keras.callbacks import TensorBoard
import pickle
import time

pickle_in = open("<ruta_local>","rb")
X= pickle.load(pickle_in)
pickle_in = open("<ruta_local>","rb")
y= pickle.load(pickle_in)
X=X/255.0

dense_layers=[0,1,2,3]
layer_sizes=[16,32,64,128]
conv_layers=[1,2,3]

#descomentar cuando se obtenga el mejor modelo
#dense_layers=[1]
#layer_sizes=[16]
#conv_layers=[2]

for dense_layer in dense_layers:
    for layer_size in layer_sizes:
        for conv_layer in conv_layers:
            NAME="COMP-{}-conv-{}-nodes-{}-dense-{}".format(conv_layer, layer_size, dense_layer, int(time.time()))
            tensorboard= TensorBoard(log_dir='logs\{}'.format(NAME))
            print(NAME)
            tensorboard= TensorBoard(log_dir='logs\{}'.format(NAME))
            model= Sequential();
            model.add(Conv2D(layer_size,(3,3),input_shape=X.shape[1:]))
            model.add(Activation("relu"))
            model.add(MaxPooling2D(pool_size=(2,2)))
            for l in range(conv_layer):
                model.add(Conv2D(layer_size,(3,3)))
                model.add(Activation("relu"))
                model.add(MaxPooling2D(pool_size=(2,2)))
            model.add(Flatten())
            for l in range(dense_layer):
                model.add(Dense(layer_size))
                model.add(Activation('relu'))            
            model.add(Dense(9))  
            model.add(Activation('softmax'))
            model.compile(loss="sparse_categorical_crossentropy",optimizer="adam", metrics=['accuracy'])
            model.fit(X, y, batch_size=32, epochs=100, validation_split=0.3,callbacks=[tensorboard])

#Abrir un anaconda cmd en el directorio raiz y ejecutar tensorboard --logdir=logs\ y copiar la URL que aparece para abrir Tensorboard en Chrome
#Una vez observado el mejor modelo en Tensorboard, se seleccionan los metaparametros y se graba el modelo:
model.save('best-COMP-CNN.model')