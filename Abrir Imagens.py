import cv2

imagem = cv2.imread('imagens/diversas/lena2.jpg',0)
print(imagem)
altura = imagem.shape[0]
largura = imagem.shape[1]
print('Altura = ', altura)
print('Largura = ', largura)
cv2.imshow('imagem', imagem)
cv2.waitKey(0)
cv2.destroyAllWindows()