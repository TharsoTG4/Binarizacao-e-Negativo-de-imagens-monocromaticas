import cv2
import matplotlib.pyplot as plt

def main():
    imagem = cv2.imread('imagens/diversas/lena2.jpg', 0)
    exibe_hist(imagem)
    limiar = int (input('Informe o Limiar: '))
    imagem_binarizada = binarizacao(imagem, limiar)
    exibe_tudo(imagem, imagem_binarizada)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def binarizacao(img, valor_limiar):
    [altura, largura] = img.shape
    img_bin = img.copy()
    for y in range(altura):
        for x in range(largura):
            if img[y,x] <= valor_limiar:
                img_bin[y,x] = 0
            else:
                img_bin[y,x] = 255
    return img_bin

def exibe_hist(img):
    plt.title('Histograma Original')
    plt.xlabel('Niveis de Cinza')
    plt.ylabel('Qnt de Pixels')
    plt.hist(img.ravel(), 256, [0, 255])
    plt.show()

def exibe_tudo(img1, img2):
    cv2.imshow('Imagem Original', img1)
    cv2.imshow('Imagem Binarizada', img2)
    plt.subplot(121)
    plt.title('Histograma Original')
    plt.xlabel('Niveis de Cinza')
    plt.ylabel('Qnt de Pixels')
    plt.hist(img1.ravel(), 256, [0, 255])

    plt.subplot(122)
    plt.title('Histograma Binarizada')
    plt.xlabel('Niveis de Cinza')
    plt.ylabel('Qnt de Pixels')
    plt.hist(img2.ravel(), 256, [0, 255])
    plt.show()

main()