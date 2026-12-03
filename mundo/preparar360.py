"""Cada 360°: emenda as bordas, amplia para 4096x2048, calcula a profundidade e calibra pelo chão
(a câmera está a 1,6 m: todo pixel de chão tem distância conhecida). Sai site360/<n>.jpg, <n>-fundo.jpg, <n>-inv.png (1/raio em 16 bits: R alto, G baixo; B = fundo)."""
import sys, cv2, numpy as np, torch
from pathlib import Path
from PIL import Image
from transformers import pipeline, AutoImageProcessor, Swin2SRForImageSuperResolution
NOMES = sys.argv[1:]; D = 'mps'; Path('site360').mkdir(exist_ok=True); ALT = 1.6
prof = pipeline('depth-estimation', model='depth-anything/Depth-Anything-V2-Small-hf', device=D)
MODELO = 'caidas/swin2SR-realworld-sr-x4-64-bsrgan-psnr'; sr = Swin2SRForImageSuperResolution.from_pretrained(MODELO).to(D).eval()


def ampliar(a):
    h, w = a.shape[:2]; T, S = 192, 16; out = np.zeros((h * 4, w * 4, 3), np.float32)
    for y in range(0, h, T):
        for x in range(0, w, T):
            y0, x0, y1, x1 = max(0, y - S), max(0, x - S), min(h, y + T + S), min(w, x + T + S)
            b = torch.from_numpy(a[y0:y1, x0:x1].copy()).permute(2, 0, 1)[None]; b = torch.nn.functional.pad(b, (0, (-b.shape[3]) % 8, 0, (-b.shape[2]) % 8), mode='replicate')
            with torch.no_grad():
                r = sr(pixel_values=b.to(D)).reconstruction[0].clamp(0, 1).permute(1, 2, 0).cpu().numpy()
            ye, xe = min(h, y + T), min(w, x + T); out[y * 4:ye * 4, x * 4:xe * 4] = r[(y - y0) * 4:(ye - y0) * 4, (x - x0) * 4:(xe - x0) * 4]
    return out


for n in NOMES:
    a = np.asarray(Image.open(f'pano/pano-{n}.png').convert('RGB')).astype(np.float32) / 255; h, w = a.shape[:2]
    k = 30; t = np.linspace(0, 1, k)[None, :, None]            # mistura a faixa da direita com a continuação espelhada da esquerda
    dif = (a[:, :1] - a[:, -1:]) / 2; a[:, :k] -= dif * (1 - t); a[:, -k:] += dif * t
    a = np.clip(a, 0, 1); g = ampliar(a); o = cv2.resize(a, (4096, 2048), interpolation=cv2.INTER_CUBIC); g = np.clip(cv2.resize(g, (4096, 2048), interpolation=cv2.INTER_AREA) * .8 + o * .2, 0, 1); g8 = (g * 255).astype(np.uint8)
    W, H = 2048, 1024; m = cv2.resize(g8, (W, H), interpolation=cv2.INTER_AREA); P = W // 4; largo = np.concatenate([m[:, -P:], m, m[:, :P]], 1)
    # profundidade em vistas planas (o modelo foi treinado em foto comum), costuradas na esfera
    d = np.asarray(prof(Image.fromarray(largo))['predicted_depth'].cpu(), np.float32).squeeze(); d = cv2.resize(d, (W + 2 * P, H), interpolation=cv2.INTER_CUBIC)[:, P:P + W]
    lat = (np.arange(H) + .5) / H; lat = (.5 - lat) * np.pi; L = np.repeat(lat[:, None], W, 1)
    chao = np.where(L < -.05, np.sin(-L) / ALT, 0)              # 1/raio se for chão
    z = (L < np.radians(-28)) & (L > np.radians(-75)); x, y = d[z], chao[z]; rng = np.random.default_rng(1); best = (0, 1, 0)
    for _ in range(600):
        i = rng.choice(len(x), 2); 
        if abs(x[i[0]] - x[i[1]]) < 1e-3: continue
        s = (y[i[0]] - y[i[1]]) / (x[i[0]] - x[i[1]]); b = y[i[0]] - s * x[i[0]]
        if s <= 0: continue
        c = (np.abs(s * x + b - y) < .035).mean()
        if c > best[0]: best = (c, s, b)
    c, s, b = best; inv = s * d + b; lo = .02
    inv = np.maximum(inv, lo)
    ehchao = np.abs(inv - chao) < np.maximum(.06, .22 * chao); inv = np.where(L < -.12, np.where(ehchao, chao, np.maximum(inv, chao)), inv)   # nada abaixo do chão
    nadir = np.clip((np.radians(-62) - L) / np.radians(8), 0, 1); inv = inv * (1 - nadir) + chao * nadir
    inv = np.clip(cv2.bilateralFilter(inv.astype(np.float32), 7, .06, 5), lo, 2.2)
    loc = cv2.GaussianBlur(cv2.erode(np.concatenate([inv[:, -80:], inv, inv[:, :80]], 1), np.ones((61, 61))), (0, 0), 10)[:, 80:-80]
    fr = cv2.dilate(((inv > loc * 1.35 + .02) & (L > np.radians(-60)) & ~(ehchao & (L < -.12))).astype(np.uint8), np.ones((9, 9))); q = 1024, 512
    fundo = cv2.inpaint(cv2.cvtColor(cv2.resize(g8, q, interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2BGR), cv2.resize(fr, q, interpolation=cv2.INTER_NEAREST), 7, cv2.INPAINT_TELEA)
    pq = cv2.resize(inv.astype(np.float32), q, interpolation=cv2.INTER_AREA); raiz = lambda v: np.sqrt(v / 2.2)
    fi = cv2.inpaint((raiz(pq) * 255).astype(np.uint8), cv2.resize(fr, q, interpolation=cv2.INTER_NEAREST), 7, cv2.INPAINT_TELEA); fi = np.maximum(0, np.minimum(fi.astype(int), (raiz(cv2.erode(pq, np.ones((5, 5)))) * 255).astype(int)) - 3).astype(np.uint8)
    v = (raiz(pq) * 65535).astype(np.uint16); cv2.imwrite(f'site360/{n}-inv.png', np.dstack([fi, (v & 255).astype(np.uint8), (v >> 8).astype(np.uint8)]))
    cv2.imwrite(f'site360/{n}.jpg', cv2.cvtColor(g8, cv2.COLOR_RGB2BGR), [1, 84]); cv2.imwrite(f'site360/{n}-fundo.jpg', cv2.resize(fundo, (2048, 1024)), [1, 78])
    cv2.imwrite(f'saida/p360-{n}.jpg', np.vstack([cv2.resize(cv2.cvtColor(g8, cv2.COLOR_RGB2BGR), (1000, 500)), cv2.applyColorMap((raiz(cv2.resize(inv.astype(np.float32), (1000, 500))) * 255).astype(np.uint8), cv2.COLORMAP_TURBO)])); print(n, 'chao', round(float(c), 2), 's', round(float(s), 3), flush=True)
