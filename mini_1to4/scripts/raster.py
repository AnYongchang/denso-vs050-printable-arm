"""Tiny z-buffer renderer (orthographic) for clean assembly pictures."""
import numpy as np, trimesh, fast_simplification as fs
def simplify(t, n=12000):
    if len(t.faces) <= n: return t
    v, f = fs.simplify(t.vertices.astype(np.float32), t.faces.astype(np.int32), target_count=n)
    return trimesh.Trimesh(v, f, process=True)
def view_matrix(az, el):
    a, e = np.radians(az), np.radians(el)
    # camera looks from direction d toward origin; z up
    d = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    right = np.cross([0, 0, 1], d); right /= np.linalg.norm(right)
    up = np.cross(d, right)
    return np.vstack([right, up, d])   # rows: screen x, screen y, depth(toward viewer)
class Scene:
    def __init__(self, az=-60, el=20):
        self.R = view_matrix(az, el); self.items = []
    def add(self, t, color, alpha=1.0, edge=False):
        try: t = trimesh.graph.smooth_shade(t, angle=np.radians(35))
        except Exception: pass
        self.items.append((t, np.array(color, float), alpha))
    def proj(self, p):
        return (np.asarray(p, float) @ self.R.T)
    def render(self, W=1400, H=1100, pad=0.06, bounds=None, light=(0.35, 0.55, 0.75)):
        allv = np.vstack([self.proj(t.vertices) for t, _, _ in self.items])
        lo, hi = (allv.min(0), allv.max(0)) if bounds is None else bounds
        span = max((hi[0] - lo[0]) / W, (hi[1] - lo[1]) / H) * (1 + 2 * pad)
        cx, cy = (lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2
        self.map = lambda q: np.c_[(q[:, 0] - cx) / span + W / 2, H / 2 - (q[:, 1] - cy) / span]
        L = np.array(light, float); L /= np.linalg.norm(L)
        Lc = L @ np.eye(3)   # light in camera coords
        img = np.ones((H, W, 3)); Z = np.full((H, W), -np.inf); ID = np.full((H, W), -1)
        for k, (t, col, alpha) in enumerate(self.items):
            P = self.proj(t.vertices); S = self.map(P); z = P[:, 2]
            N = t.vertex_normals @ self.R.T
            for fi, (a, b, c) in enumerate(t.faces):
                xs = S[[a, b, c], 0]; ys = S[[a, b, c], 1]
                x0, x1 = int(max(np.floor(xs.min()), 0)), int(min(np.ceil(xs.max()), W - 1))
                y0, y1 = int(max(np.floor(ys.min()), 0)), int(min(np.ceil(ys.max()), H - 1))
                if x1 < x0 or y1 < y0: continue
                gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
                d = (ys[1] - ys[2]) * (xs[0] - xs[2]) + (xs[2] - xs[1]) * (ys[0] - ys[2])
                if abs(d) < 1e-12: continue
                w0 = ((ys[1] - ys[2]) * (gx - xs[2]) + (xs[2] - xs[1]) * (gy - ys[2])) / d
                w1 = ((ys[2] - ys[0]) * (gx - xs[2]) + (xs[0] - xs[2]) * (gy - ys[2])) / d
                w2 = 1 - w0 - w1
                m = (w0 >= -1e-6) & (w1 >= -1e-6) & (w2 >= -1e-6)
                if not m.any(): continue
                zz = w0 * z[a] + w1 * z[b] + w2 * z[c]
                zb = Z[y0:y1 + 1, x0:x1 + 1]
                m &= zz > zb
                if not m.any(): continue
                n = w0[m, None] * N[a] + w1[m, None] * N[b] + w2[m, None] * N[c]
                n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9
                sh = 0.38 + 0.62 * np.clip(n @ Lc, 0, 1) + 0.12 * np.clip(n[:, 2], 0, 1) ** 8
                zb[m] = zz[m]
                sub = img[y0:y1 + 1, x0:x1 + 1]
                sub[m] = np.clip(col[None, :] * sh[:, None], 0, 1)
                ID[y0:y1 + 1, x0:x1 + 1][m] = k
        # outline: id changes or depth jumps
        e = np.zeros((H, W), bool)
        e[:, 1:] |= ID[:, 1:] != ID[:, :-1]; e[1:, :] |= ID[1:, :] != ID[:-1, :]
        Zf = np.where(np.isfinite(Z), Z, -1e6)
        e[:, 1:] |= np.abs(Zf[:, 1:] - Zf[:, :-1]) > 2.0 / 1 * span * 6; e[1:, :] |= np.abs(Zf[1:, :] - Zf[:-1, :]) > span * 12
        img[e] = img[e] * 0.35
        self.img = img; self.W, self.H = W, H
        return img
    def to_px(self, p3):
        return self.map(self.proj(np.atleast_2d(p3)))
