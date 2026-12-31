# Módulo 16 · Aprendizaje profundo y visión por computadora · Material adicional. Autor: Ignacio David Vázquez Pérez. Véase CREDITOS.md.
#%%
import tensorflow as tf
config = tf.compat.v1.ConfigProto()
config.gpu_options.allow_growth = True
session = tf.compat.v1.Session(config=config)
from imageai.Detection import ObjectDetection
#%%
#  objeto de la clase de detección de objeto
obj_detect = ObjectDetection()
# configurar y cargar el modelo YOLO
# obj_detect.setModelTypeAsTinyYOLOv3()
obj_detect.setModelTypeAsYOLOv3()
#%%
# cargar el modelo real. 
obj_detect.setModelPath("<ruta_local>")
# obj_detect.setModelPath("<ruta_local>")

obj_detect.loadModel()
# capturar la transmisión de cámara
import cv2
cam_feed = cv2.VideoCapture(0)
#  definir la altura y el ancho del marco
cam_feed.set(cv2.CAP_PROP_FRAME_WIDTH, 450)
cam_feed.set(cv2.CAP_PROP_FRAME_HEIGHT, 350)
# dentro del ciclo, el método del objeto devuelto por el lee el siguiente cuadro capturado por la cámara web
# El cuadro capturado luego se pasa al imagen_de_entrada atributo del método de la clase ObjectDetection
# El atributo también se establece en "matriz", ya que el método devuelve marcos que contienen nuestros objetos detectados
# El proceso continúa hasta que presione la tecla "q" o "ESC" en su teclado
while True:    
    ret, img = cam_feed.read()   
    annotated_image, preds = obj_detect.detectObjectsFromImage(input_image=img,
                    input_type="array",
                    output_type="array",
                    display_percentage_probability=True,
                    display_object_name=True)

    cv2.imshow("", annotated_image)     
    
    if (cv2.waitKey(1) & 0xFF == ord("q")) or (cv2.waitKey(1)==27):
        break

cam_feed.release()
cv2.destroyAllWindows()


# %%
