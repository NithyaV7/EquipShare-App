"""Draws the EquiShare logo (a green leaf held in a bowl) and writes every icon size.
Run from the project folder:  python3 branding/make_logo.py   (needs: pip install pillow)
STYLE 'leaf_on_white' is a green leaf on a white tile. STYLE 'white_on_green' is a white leaf on a green tile.
Change STYLE or GREEN, run it again, then commit the files it writes."""
import os
from PIL import Image, ImageDraw

STYLE = 'leaf_on_white'
GREEN = (46, 125, 58)      # #2E7D3A, the app's main green
LIGHT = (207, 232, 209)    # soft green outline for the white tile
WHITE = (255, 255, 255)
SS = 4                     # draw 4x bigger, then shrink, for smooth edges


def colours(style):
    if style == 'white_on_green':
        return GREEN, WHITE, GREEN   # tile, shapes, vein
    return WHITE, GREEN, WHITE


def bez3(p0, p1, p2, p3, n=60):
    pts = []
    for i in range(n + 1):
        t = i / n
        a, b, c, d = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t ** 2, t ** 3
        pts.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0],
                    a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return pts


def bez2(p0, p1, p2, n=60):
    pts = []
    for i in range(n + 1):
        t = i / n
        a, b, c = (1 - t) ** 2, 2 * (1 - t) * t, t ** 2
        pts.append((a * p0[0] + b * p1[0] + c * p2[0], a * p0[1] + b * p1[1] + c * p2[1]))
    return pts


def draw_logo(size, rounded=True, content_scale=1.0, style=None):
    style = style or STYLE
    tile, shape, vein = colours(style)
    big = size * SS
    img = Image.new('RGBA', (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    k = big / 512.0
    if rounded:
        d.rounded_rectangle([0, 0, big - 1, big - 1], radius=int(112 * k), fill=tile + (255,))
        if style == 'leaf_on_white':  # thin outline so the tile shows on white screens
            d.rounded_rectangle([0, 0, big - 1, big - 1], radius=int(112 * k), outline=LIGHT + (255,),
                                width=max(2, int(6 * k)))
    else:
        d.rectangle([0, 0, big, big], fill=tile + (255,))

    def tf(p):  # scale shapes around the centre (used for the maskable icons)
        x = 256 + (p[0] - 256) * content_scale
        y = 256 + (p[1] - 256) * content_scale
        return (x * k, y * k)

    # leaf
    upper = bez3((150, 360), (130, 215), (250, 135), (372, 142))
    lower = bez3((372, 142), (395, 255), (300, 385), (150, 360))
    d.polygon([tf(p) for p in upper + lower], fill=shape)

    # vein
    w = int(10 * k * content_scale)
    a, b = tf((172, 338)), tf((340, 176))
    d.line([a, b], fill=vein, width=w)
    for c in (a, b):
        d.ellipse([c[0] - w / 2, c[1] - w / 2, c[0] + w / 2, c[1] + w / 2], fill=vein)

    # bowl (two hands holding the leaf)
    bowl = [tf(p) for p in bez2((118, 392), (256, 500), (394, 392), n=400)]
    bw = 24 * k * content_scale
    for c in bowl:  # round brush along the curve gives a smooth, even stroke
        d.ellipse([c[0] - bw / 2, c[1] - bw / 2, c[0] + bw / 2, c[1] + bw / 2], fill=shape)

    return img.resize((size, size), Image.LANCZOS)


def save(img, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path)


if __name__ == '__main__':
    save(draw_logo(512), 'assets/branding/logo.png')
    for name, px in [('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)]:
        save(draw_logo(px), f'branding/android/mipmap-{name}/ic_launcher.png')
    save(draw_logo(32), 'branding/web/favicon.png')
    save(draw_logo(192), 'branding/web/icons/Icon-192.png')
    save(draw_logo(512), 'branding/web/icons/Icon-512.png')
    save(draw_logo(192, rounded=False, content_scale=0.72), 'branding/web/icons/Icon-maskable-192.png')
    save(draw_logo(512, rounded=False, content_scale=0.72), 'branding/web/icons/Icon-maskable-512.png')
    # the other style, for comparison only
    other = 'white_on_green' if STYLE == 'leaf_on_white' else 'leaf_on_white'
    save(draw_logo(512, style=other), f'branding/other_style_{other}.png')
    print('Logo files written.')
