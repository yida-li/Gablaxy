# Quick matplotlib preview of an STL: python3 render.py model.stl out.png
import sys, numpy as np, trimesh, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
m = trimesh.load(sys.argv[1])
out = sys.argv[2]
views = [(12, -70, "Front"), (12, -20, "Side"), (-25, -60, "From below (overhangs)")]
fig = plt.figure(figsize=(15, 6.5), dpi=130, facecolor="#0b0e14")
light = np.array([0.4, -0.8, 0.6]); light /= np.linalg.norm(light)
for i, (el, az, title) in enumerate(views):
    ax = fig.add_subplot(1, 3, i + 1, projection="3d", facecolor="#0b0e14")
    tri = m.vertices[m.faces]
    shade = np.clip(m.face_normals @ light, 0, 1) * 0.75 + 0.25
    base = np.array([0.72, 0.74, 0.78])
    cols = np.clip(shade[:, None] * base, 0, 1)
    ax.add_collection3d(Poly3DCollection(tri, facecolors=cols, edgecolors="none"))
    b = m.bounds; c = b.mean(0); r = (b[1] - b[0]).max() / 2
    ax.set_xlim(c[0]-r, c[0]+r); ax.set_ylim(c[1]-r, c[1]+r); ax.set_zlim(c[2]-r, c[2]+r)
    ax.set_box_aspect((1, 1, 1)); ax.view_init(el, az); ax.set_axis_off()
    ax.set_title(title, color="#e6edf5", fontsize=12)
plt.tight_layout(); plt.savefig(out, facecolor=fig.get_facecolor()); print("ok")
