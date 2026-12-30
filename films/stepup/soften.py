"""Gives the opening picture the soft background of a real camera: everything behind the ledge is out of focus, and the sun is warm.
python3 soften.py    cinema/00000.png -> cinema/plate.png"""
import cv2, numpy as np
im = cv2.imread("cinema/00000.png")[..., :3].astype(np.float32); Y = 1341; a = im[:Y].copy(); lum = a.min(2)
sun = lum > 225; n, lab, st, _ = cv2.connectedComponentsWithStats(sun.astype(np.uint8)); warm = np.array([92, 176, 255], np.float32); big = np.argmax(st[1:, 4]) + 1; a[lab == big] = warm; m = cv2.dilate((sun & (lab != big)).astype(np.uint8), np.ones((5, 5))) > 0; a[m] = np.array([110, 200, 255], np.float32) * 1.25
a = a * .86 + np.array([92, 70, 104], np.float32) * .14                    # a little haze in front of the city
g = lambda q, s: cv2.GaussianBlur(q, (0, 0), s, borderType=cv2.BORDER_REFLECT); disc = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (37, 37)).astype(np.float32); disc /= disc.sum(); lin = np.power(np.clip(a, 0, 400) / 255, 2.2); b = cv2.filter2D(lin, -1, disc, borderType=cv2.BORDER_REFLECT); b = g(b, 2.5); s_ = np.zeros(a.shape, np.float32); s_[lab == big] = np.array([.10, .34, .70], np.float32); b = b + g(s_, 90) * 1.5 + g(s_, 30) * .25
im[:Y] = np.clip(np.power(b, 1 / 2.2), 0, 1) * 255; y = np.linspace(0, 1, 1920 - 1568)[:, None, None]; im[1568:] *= 1 - .35 * y; cv2.imwrite("cinema/plate.png", im.astype(np.uint8))
