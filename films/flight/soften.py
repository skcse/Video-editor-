"""Makes the hall behind the table soft and foggy, like a real photo. The table stays sharp.
python3 soften.py [IN OUT]    cinema/00000.png -> cinema/plate.png"""
import cv2, sys, numpy as np
a, o = sys.argv[1:3] if len(sys.argv) > 2 else ("cinema/00000.png", "cinema/plate.png"); im = cv2.imread(a)[..., :3]; im = cv2.resize(im, (1080, 1920), interpolation=cv2.INTER_CUBIC) if im.shape[1] != 1080 else im; im = im.astype(np.float32)
EDGE = 1328                                       # the far edge of the table in the picture
top = im[:EDGE].copy(); y = np.linspace(0, 1, EDGE)[:, None, None]; fog = np.array([214, 200, 186], np.float32); d = np.clip((y - .30) / .45, 0, 1) * np.clip((1.0 - y) / .22, .35, 1); top = top * (1 - .30 * d) + fog * .30 * d
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)).astype(np.float32); k /= k.sum(); lin = np.power(np.clip(top, 0, 255) / 255, 2.2); lin = np.where(lin.min(2, keepdims=True) > .97, lin * 1.8, lin * .92); b = cv2.filter2D(lin, -1, k, borderType=cv2.BORDER_REFLECT); b = cv2.GaussianBlur(b, (0, 0), 2, borderType=cv2.BORDER_REFLECT)
im[:EDGE] = np.clip(np.power(b, 1 / 2.2), 0, 1) * 255; q = np.linspace(0, 1, 420)[:, None, None]; im[-420:] *= 1 - .45 * q; cv2.imwrite(o, im.astype(np.uint8))
