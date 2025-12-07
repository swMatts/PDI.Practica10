from PIL import Image
import math

# parámetros ajustables

# cilíndrica
R = 800 / math.pi     # radio

# ondas
A = 25                # amplitud horizontal
B = 25                # amplitud vertical
T = 90                # periodo de onda

# pinchar/apretar
k = 1.4               # k > 1 aprieta, k < 1 expande

# mapeo con superficie gris
alpha = 35            # desplazamiento horizontal según gris
beta  = 35            # desplazamiento vertical según gris

img_color = Image.open("imagen.jpg").convert("RGB")
img_gray  = Image.open("imagen_gray.jpg").convert("L")

w, h = img_color.size
pix_color = img_color.load()
pix_gray  = img_gray.load()

# transformación cilíndrica por cuadrantes

out_cil = Image.new("RGB", (w, h))
pc = out_cil.load()

for x in range(w):
    for y in range(h):

        # identificar cuadrante
        if x >= w/2 and y <  h/2:      # I
            xn = int(R * math.sin(x / R))
            yn = y

        elif x < w/2 and y < h/2:      # II
            xn = x
            yn = int(R * math.sin(y / R))

        elif x < w/2 and y >= h/2:     # III
            xn = x
            yn = int(R * math.sin(y / R))

        else:                          # IV
            xn = int(R * math.sin(x / R))
            yn = y

        # asignación si está dentro de límites
        if 0 <= xn < w and 0 <= yn < h:
            pc[x, y] = pix_color[xn, yn]
        else:
            pc[x, y] = (0, 0, 0)

out_cil.save("resultado_cilindrica_cuadrantes.png")

# transformación de ondas

out_ondas = Image.new("RGB", (w, h))
po = out_ondas.load()

for x in range(w):
    for y in range(h):

        xn = int(x + A * math.sin(2 * math.pi * y / T))
        yn = int(y + B * math.sin(2 * math.pi * x / T))

        if 0 <= xn < w and 0 <= yn < h:
            po[x, y] = pix_color[xn, yn]
        else:
            po[x, y] = (0, 0, 0)

out_ondas.save("resultado_ondas.png")

# transformación pinchar/apretar

out_pinch = Image.new("RGB", (w, h))
pp = out_pinch.load()

cx, cy = w // 2, h // 2  # centro

for x in range(w):
    for y in range(h):

        dx = x - cx
        dy = y - cy
        r = math.sqrt(dx * dx + dy * dy)
        theta = math.atan2(dy, dx)

        rn = r ** k  # transformación radial

        xn = int(cx + rn * math.cos(theta))
        yn = int(cy + rn * math.sin(theta))

        if 0 <= xn < w and 0 <= yn < h:
            pp[x, y] = pix_color[xn, yn]
        else:
            pp[x, y] = (0, 0, 0)

out_pinch.save("resultado_pinchar.png")

# mapeo usando superficie gris

out_map = Image.new("RGB", (w, h))
pm = out_map.load()

for x in range(w):
    for y in range(h):

        g = pix_gray[x, y] / 255  # normalizar

        xn = int(x + alpha * g)
        yn = int(y + beta * g)

        if 0 <= xn < w and 0 <= yn < h:
            pm[x, y] = pix_color[xn, yn]
        else:
            pm[x, y] = (0, 0, 0)

out_map.save("resultado_mapeo_gris.png")


print("Archivos creados:")
print(" - resultado_cilindrica_cuadrantes.png")
print(" - resultado_ondas.png")
print(" - resultado_pinchar.png")
print(" - resultado_mapeo_gris.png")
