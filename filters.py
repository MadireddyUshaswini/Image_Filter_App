from PIL import ImageFilter


def grayscale_filter(img):
    return img.convert("L")

def blur_filter(img):
    return img.filter(ImageFilter.GaussianBlur(radius=5))

def edge_filter(img):
    gray = img.convert("L")
    return gray.filter(ImageFilter.FIND_EDGES)
def sepia_filter(img):
    
    img = img.convert("RGB")

    width, height = img.size
    pixels = img.load()

    for y in range(height):
        for x in range(width):

            r, g, b = pixels[x, y]

            tr = int(0.393 * r + 0.769 * g + 0.189 * b)
            tg = int(0.349 * r + 0.686 * g + 0.168 * b)
            tb = int(0.272 * r + 0.534 * g + 0.131 * b)

            pixels[x, y] = (
                min(255, tr),
                min(255, tg),
                min(255, tb)
            )

    return img