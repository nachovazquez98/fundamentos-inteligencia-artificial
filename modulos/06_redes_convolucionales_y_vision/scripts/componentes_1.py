# Módulo 16 · Aprendizaje profundo y visión por computadora · Material adicional. Autor: Ignacio David Vázquez Pérez. Véase CREDITOS.md.
# -*- coding: utf-8 -*-
"""
Created on Tue Sep 24 20:34:05 2019
"""

import numpy as np #librerías para manejo de matrices y operaciones con arreglos.
import os #librerías para interactuar con el sistema operativo y los directorios de almacenamiento.
import cv2 #librerías para preproceamiento de imágenes.
import pickle #Librerías para manejo de datos en disco.
import random #librerías para manejo de operaciones con números aleatorios.

#Conjunto de imágenes de Kaggle de componentes para detección
CATEGORIES= ["Electrolytic-capacitor","heat-sink","induction-coil","LED","memory-chip",
             "microprocessor","potentiometer","semiconductor-diode","transistor"]
IMG_SIZE=50

training_data=[]
def create_training_data(): #Se construye una clase con la información anterior.    
    DATADIR= "<ruta_local>" #Nota "\t" parece reservado, por lo que cualquier directorio que comienze con t deberá escribirse "\\t"   
    for category in CATEGORIES:  #El ciclo permite iterar entre un subdirectorio y otro.
        path= os.path.join (DATADIR, category) #Crea una dirección dinámica para cada imagen.
        class_num=CATEGORIES.index(category) #Clasifica binariamente la categoria (subdirectorio) a la que pertenece cada imagen.
        for img in os.listdir(path): #mediante el comando listdir se listan los archivos del subdirectorio actual.
            try:
                img_array = cv2.imread(os.path.join(path,img), cv2.IMREAD_GRAYSCALE) #lee la imagen y la convierte en un matriz de escala de grises.
                new_array= cv2.resize(img_array,(IMG_SIZE, IMG_SIZE)) #ajusta el tamaño de la imagen.
                training_data.append([new_array, class_num]) #concatena cada archivo con su etiqueta correspondiente según la clasificación.
            except Exception as e:
                pass
create_training_data()
random.shuffle(training_data)

testing_data=[]
def create_testing_data(): #Se construye una clase con la información anterior.    
    DATADIR= "<ruta_local>" #Nota "\t" parece reservado, por lo que cualquier directorio que comienze con t deberá escribirse "\\t"   
    for category in CATEGORIES:  #El ciclo permite iterar entre un subdirectorio y otro.
        path= os.path.join (DATADIR, category) #Crea una dirección dinámica para cada imagen.
        class_num=CATEGORIES.index(category) #Clasifica binariamente la categoria (subdirectorio) a la que pertenece cada imagen.
        for img in os.listdir(path): #mediante el comando listdir se listan los archivos del subdirectorio actual.
            try:
                img_array = cv2.imread(os.path.join(path,img), cv2.IMREAD_GRAYSCALE) #lee la imagen y la convierte en un matriz de escala de grises.
                new_array= cv2.resize(img_array,(IMG_SIZE, IMG_SIZE)) #ajusta el tamaño de la imagen.
                testing_data.append([new_array, class_num]) #concatena cada archivo con su etiqueta correspondiente según la clasificación.
            except Exception as e:
                pass
create_testing_data()
random.shuffle(testing_data)

#Se agrega a cada imagen, su clasificación correspondiente y se crea la dupla (input, output)
in_train=[] 
out_train=[]
for features, label in training_data: 
    in_train.append(features)
    out_train.append(label)
in_train=np.array(in_train).reshape(-1, IMG_SIZE, IMG_SIZE,1) #Esta operación es obligatoria en tensorflow

in_test=[] 
out_test=[]
for features, label in testing_data: 
    in_test.append(features)
    out_test.append(label)
in_test=np.array(in_test).reshape(-1, IMG_SIZE, IMG_SIZE,1) #Esta operación es obligatoria en tensorflow
#Se guardan los datos de cada arreglo de entrada, prueba y validación en disco.

pickle_out=open("<ruta_local>","wb")
pickle.dump(in_train, pickle_out)
pickle_out.close()
pickle_out=open("<ruta_local>","wb")
pickle.dump(out_train, pickle_out)
pickle_out.close()

pickle_out=open("<ruta_local>","wb")
pickle.dump(in_test, pickle_out)
pickle_out.close()
pickle_out=open("<ruta_local>","wb")
pickle.dump(out_test, pickle_out)
pickle_out.close()
