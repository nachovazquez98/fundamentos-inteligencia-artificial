# Módulo 16 · Aprendizaje profundo y visión por computadora · Material adicional. Autor: Ignacio David Vázquez Pérez. Véase CREDITOS.md.
# -*- coding: utf-8 -*-
"""
Created on Mon Sep  9 18:23:32 2019
"""
import cv2
import tensorflow as tf

CATEGORIES= ["Perro", "Gato"]  #0=Perro, #1=Gato

def prepare(filepath):
    IMG_SIZE=50
    img_array = cv2.imread(filepath, cv2.IMREAD_GRAYSCALE)
    new_array= cv2.resize(img_array,(IMG_SIZE, IMG_SIZE))
    return new_array.reshape(-1, IMG_SIZE, IMG_SIZE, 1)

model= tf.keras.models.load_model("32x2-CNN.model")

for x in range(6):
    prediction = model.predict([prepare('mi_prueba{}.jpg'.format(x+1))])
    print(CATEGORIES[int(prediction[0][0])])
