# Módulo 16 · Aprendizaje profundo y visión por computadora · Material adicional. Autor: Ignacio David Vázquez Pérez. Véase CREDITOS.md.
# -*- coding: utf-8 -*-
"""
Created on Mon Jun  3 13:29:10 2019
"""
import numpy as np;
import pandas as pd;
from pandas import DataFrame

kernel_size=3;
kernel_pool=2;
data_raw= pd.read_excel('NoCross6.xlsx','Sheet1');
kernel1=np.array([[1,-1,-1],[-1,1,-1],[-1,-1,1]]);
kernel2=np.array([[1,-1,1],[-1,1,-1],[1,-1,1]]);
kernel3=np.array([[-1,-1,1],[-1,1,-1],[1,-1,-1]]);
conv_slide=2;
pool_slide=1;
def my_range(start, end, step):
    while start <= end:
        yield start
        start += step;
def convolution(kernel,kernel_size,slide):
    data=np.zeros((kernel_size,kernel_size));
    ch_map=np.zeros((kernel_size,kernel_size));
    l=0; #row position
    for s1 in my_range(0,kernel_size+1,slide):
        m=0; #column position
        for s2 in my_range(0,kernel_size+1,slide):        
            for i in range(0,kernel_size):
                for j in range (0,kernel_size):
                    data[i][j]=data_raw[i+s1][j+s2];           
            conv=np.multiply(data,kernel);
            ch_map[l][m]=np.sum(conv);
            m=m+1;
        l=l+1;
    return ch_map
def pooling(pool_type,char_map,slide):
    data=np.zeros((kernel_pool,kernel_pool));
    sel_mx=np.zeros((kernel_pool,kernel_pool));
    l=0; #row position
    for s1 in my_range(0,kernel_pool-1,slide):
        m=0; #column position
        for s2 in my_range(0,kernel_pool-1,slide):        
            for i in range(0,kernel_pool):
                for j in range (0,kernel_pool):
                    data[i][j]=char_map[i+s1][j+s2];           
                    if pool_type=="maxpool":
                        sel_mx[s1][s2]=np.max(data);
                    else:
                        sel_mx[s1][s2]=np.average(data);            
            m=m+1;
        l=l+1;
    return sel_mx

char_map1= convolution(kernel1,kernel_size,conv_slide)
char_map2= convolution(kernel2,kernel_size,conv_slide)
char_map3= convolution(kernel3,kernel_size,conv_slide)
sel_matrix1= pooling("maxpool",char_map1,pool_slide)
sel_matrix2= pooling("maxpool",char_map2,pool_slide)
sel_matrix3= pooling("maxpool",char_map3,pool_slide)
mlp_input=np.concatenate((sel_matrix1.flatten(),sel_matrix2.flatten(),sel_matrix3.flatten()),axis=0)
#df=DataFrame(mlp_input) #Convert to Data Frame for excel writing
#export_excel=df.to_excel('MLP20.xlsx',index=None, header=True) #Create mlp input in excel file
