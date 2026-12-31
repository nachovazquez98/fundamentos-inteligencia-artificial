# Módulo 16 · Aprendizaje profundo y visión por computadora · Material adicional. Autor: Ignacio David Vázquez Pérez. Véase CREDITOS.md.
# -*- coding: utf-8 -*-
"""
Created on Mon Sep  9 18:23:32 2019
"""
import pickle
import tensorflow as tf
import numpy as np

model= tf.keras.models.load_model("best-COMP-CNN.model")

pickle_in = open("<ruta_local>","rb")
X_val= pickle.load(pickle_in)

pickle_in = open("<ruta_local>","rb")
y_val= pickle.load(pickle_in)

#Se prueba la funcionalidad con datos nuevos
score=model.predict(X_val)

#Se evalua la precisión real del modelo
#hits=0
#fails=0
#for x in range(len(y_val)):
#    if np.round(score[x])==y_val[x]:
#        hits+=1
#    else:
#        fails+=1
#print("hits=",hits,"failures=",fails, "real acc=",hits/len(y_val))

