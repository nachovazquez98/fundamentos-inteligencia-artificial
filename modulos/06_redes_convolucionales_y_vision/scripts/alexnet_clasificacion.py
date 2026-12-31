# Módulo 16 · Aprendizaje profundo y visión por computadora · Material adicional. Autor: Ignacio David Vázquez Pérez. Véase CREDITOS.md.
import json
import torch
import torchvision.transforms as transforms
from PIL import Image
from alexnet_pytorch import AlexNet
import itertools
#%%
#################################
def process_image(input_image):
    # Preprocess image
    preprocess = transforms.Compose([
    transforms.ToPILImage(),
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])
    input_tensor = preprocess(input_image)
    input_batch = input_tensor.unsqueeze(0)  # create a mini-batch as expected by the model
    return input_tensor, input_batch

# Load class names
labels_map = json.load(open("labels_map.txt"))
labels_map = [labels_map[str(i)] for i in range(1000)]
# Classify with AlexNet
model = AlexNet.from_pretrained("alexnet")
model.eval()
#############################################################
# capturar la transmisión de cámara
import cv2
cam_feed = cv2.VideoCapture(0)
#  definir la altura y el ancho del marco
cam_feed.set(cv2.CAP_PROP_FRAME_WIDTH, 650)
cam_feed.set(cv2.CAP_PROP_FRAME_HEIGHT, 750)
# dentro del ciclo, el método del objeto devuelto por el lee el siguiente cuadro capturado por la cámara web
# El cuadro capturado luego se pasa al imagen_de_entrada atributo del método de la clase ObjectDetection
# El atributo también se establece en "matriz", ya que el método devuelve marcos que contienen nuestros objetos detectados
# El proceso continúa hasta que presione la tecla "q" o "ESC" en su teclado
# while True:
import time

while True:
    start = time.time()    
    ret, img = cam_feed.read() 
    input_tensor, input_batch = process_image(img)
    # move the input and model to GPU for speed if available
    if torch.cuda.is_available():
        input_batch = input_batch.to("cuda")
        model.to("cuda")
    with torch.no_grad():
        logits = model(input_batch)
    preds = torch.topk(logits, k=3).indices.squeeze(0).tolist()
################################
    label0 = labels_map[preds[0]]
    prob0 = torch.softmax(logits, dim=1)[0, preds[0]].item()
    label1 = labels_map[preds[1]]
    prob1 = torch.softmax(logits, dim=1)[0, preds[1]].item()
    label2 = labels_map[preds[2]]
    prob2 = torch.softmax(logits, dim=1)[0, preds[2]].item()
# ############################################
    # print("-----")
    # for idx in preds:
    #     label = labels_map[idx]
    #     prob = torch.softmax(logits, dim=1)[0, idx].item()
    #     print(f"{label:<75} ({prob * 100:.2f}%)")
#####################################
    # Show top categories per image
    # top5_prob, top5_catid = torch.topk(probabilities, 5)
    # for i in range(top5_prob.size(0)):
    #     print(labels_map[top5_catid[i]], top5_prob[i].item())
#######################################
    # annotated_image, preds = obj_detect.detectObjectsFromImage(input_image=img,
    #                 input_type="array",
    #                 output_type="array",
    #                 display_percentage_probability=True,
    #                 display_object_name=True)

    cv2.imshow("",img)
    listname = [[label0],[round(prob0,2)],[label1],[round(prob1,2)],[label2],[round(prob2,2)]]
    for x in itertools.zip_longest(*listname, fillvalue="-"):
         print('|\t|'.join([str(e) for e in x]))
         time.sleep(max(1./25 - (time.time() - start), 0))  
    # print(str() + ' ' + str(prob0)+"\n\n\n"+str(label1) + ' ' + str(prob2)+ str(prob2))
    
    # cv2.putText(str(label + prob), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 1, cv2.LINE_AA)
    
    if (cv2.waitKey(1) & 0xFF == ord("q")) or (cv2.waitKey(1)==27):
        break

cam_feed.release()
cv2.destroyAllWindows()

