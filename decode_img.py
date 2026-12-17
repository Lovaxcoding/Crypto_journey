from PIL import Image
import numpy as np

img1 = Image.open("flag_7ae18c704272532658c10b5faad06d74.png").convert("RGB")
img2 = Image.open("lemur_ed66878c338e662d3473f0d98eedbd0d.png").convert("RGB")

a = np.array(img1, dtype=np.uint8)
b = np.array(img2, dtype=np.uint8)

# Si les dimensions diffèrent, on recadre à la taille minimale
h = min(a.shape[0], b.shape[0])
w = min(a.shape[1], b.shape[1])
a = a[:h, :w]
b = b[:h, :w]

out = np.bitwise_xor(a, b)

Image.fromarray(out, "RGB").save("xor_result.png")
print("Image sauvegardée : xor_result.png")