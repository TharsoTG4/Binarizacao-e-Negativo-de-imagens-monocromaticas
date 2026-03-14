import cv2
import matplotlib.pyplot as plt

def main():
    imagem = cv2.imread('imagens/diversas/lena2.jpg',0)
    resultante = negativo(imagem)
    exibe(imagem, resultante)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def negativo(r):
    maximo = r.max()
    s = maximo - r
    return s

def exibe(in_img, out_img):
    cv2.imshow('Imagem de entrada', in_img)
    cv2.imshow('Imagem de saida', out_img)
    plt.subplot(121)
    plt.title('Histograma Original')
    plt.xlabel('Niveis de cinza')
    plt.ylabel('Qnt de pixels')
    plt.hist(in_img.ravel(), 256, [0, 255])

    plt.subplot(122)
    plt.title('Histograma Negativo')
    plt.xlabel('Niveis de cinza')
    plt.ylabel('Qnt de pixels')
    plt.hist(out_img.ravel(), 256, [0, 255])
    plt.show()

main()