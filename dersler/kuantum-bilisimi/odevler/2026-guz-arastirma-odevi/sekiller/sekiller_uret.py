"""Sekillerin uretimi (siyah metin, gri tonlama; FU FBE Tez Yazim Kilavuzu 2.5)."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyBboxPatch
plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 13, "text.color": "k",
                     "axes.labelcolor": "k", "xtick.color": "k", "ytick.color": "k", "axes.edgecolor": "k"})

# Sekil 2.1 - Bloch kuresi
fig = plt.figure(figsize=(5.2, 5.2)); ax = fig.add_subplot(111, projection="3d")
u, v = np.mgrid[0:2*np.pi:48j, 0:np.pi:24j]
ax.plot_wireframe(np.cos(u)*np.sin(v), np.sin(u)*np.sin(v), np.cos(v), color="0.8", linewidth=0.4)
t = np.linspace(0, 2*np.pi, 200)
ax.plot(np.cos(t), np.sin(t), 0, color="0.4", lw=0.9); ax.plot(np.cos(t), 0*t, np.sin(t), color="0.4", lw=0.9)
for d, lab in [((0, 0, 1.35), "|0⟩"), ((0, 0, -1.5), "|1⟩"), ((1.55, 0, 0), "x, |+⟩"), ((0, 1.5, 0), "y, |+i⟩")]:
    ax.text(*d, lab, fontsize=15)
for vec in [(0, 0, 1.25), (1.25, 0, 0), (0, 1.25, 0)]:
    ax.quiver(0, 0, 0, *vec, color="k", arrow_length_ratio=0.08, lw=1)
th, ph = np.pi/3, np.pi/4
r = np.array([np.sin(th)*np.cos(ph), np.sin(th)*np.sin(ph), np.cos(th)])
ax.quiver(0, 0, 0, *r, color="k", arrow_length_ratio=0.1, lw=3)
ax.text(r[0]+0.05, r[1]+0.05, r[2]+0.12, "|ψ⟩", fontsize=17)
ax.plot([0, r[0]], [0, r[1]], [0, 0], "--", color="k", lw=1); ax.plot([r[0], r[0]], [r[1], r[1]], [0, r[2]], ":", color="k", lw=1)
ax.text(0.12, 0.05, 0.6, "θ", fontsize=16); ax.text(0.5, 0.12, -0.08, "φ", fontsize=16)
ax.set_axis_off(); ax.set_box_aspect([1, 1, 1]); ax.view_init(elev=20, azim=30)
plt.tight_layout(); plt.savefig("fig_bloch.png", dpi=220, bbox_inches="tight"); plt.close()

# Sekil 3.1 - Karmasiklik siniflari
fig, ax = plt.subplots(figsize=(8, 6)); ax.set_xlim(0, 10); ax.set_ylim(0, 8); ax.set_aspect("equal"); ax.axis("off")
def box(x, y, w, h, label, gray, fs=15):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.3", fc=gray, ec="k", lw=1.2))
    ax.text(x+0.25, y+h-0.45, label, fontsize=fs, fontweight="bold")
box(0.2, 0.2, 9.6, 7.6, "PSPACE", "0.97"); box(0.6, 0.6, 8.8, 6.6, "PP", "0.92")
box(1.0, 1.0, 8.0, 5.6, "BQP", "0.86", fs=17); box(1.4, 1.4, 7.2, 4.1, "BPP", "0.80")
box(1.8, 1.8, 6.4, 3.1, "P", "0.72", fs=17)
ax.add_patch(Ellipse((7.5, 3.3), 3.7, 5.0, fc="none", ec="k", lw=2.0, ls="--"))
ax.text(7.2, 5.45, "NP", fontsize=17, fontweight="bold")
ax.text(8.15, 4.35, "NP-tam\n(SAT, 3-renklendirme)", fontsize=11, ha="center")
ax.text(3.0, 2.95, "Çarpma, sıralama,\nen kısa yol, asallık", fontsize=11, ha="center")
ax.text(5.3, 4.05, "Çarpanlara ayırma,\nayrık logaritma\n(Shor algoritması)", fontsize=11, ha="center")
ax.text(8.7, 2.0, "BQP\ndışı?", fontsize=11, ha="center")
plt.tight_layout(); plt.savefig("fig_complexity.png", dpi=220, bbox_inches="tight"); plt.close()

# Sekil 3.2 - Olceklenme
n = np.linspace(4, 60, 200)
fig, ax = plt.subplots(figsize=(7.5, 4.3))
ax.semilogy(n, 2**n, "k-", lw=2.2, label="Kaba kuvvet arama: O(2ⁿ)")
ax.semilogy(n, 2**(n/2), "k--", lw=2.2, label="Grover: O(2^(n/2))")
ax.semilogy(n, np.exp(1.9*(n*np.log(2))**(1/3)*(np.log(n*np.log(2)))**(2/3)), "k-.", lw=2.2, label="GNFS çarpanlara ayırma: exp(O(n^(1/3) log^(2/3) n))")
ax.semilogy(n, n**3*np.log(n), "k:", lw=2.6, label="Shor: O(n³ log n)")
ax.set_xlabel("Problem boyutu n (bit)"); ax.set_ylabel("İşlem sayısı (logaritmik ölçek)")
ax.grid(alpha=.3, which="both", color="0.6"); ax.legend(fontsize=11, framealpha=1)
plt.tight_layout(); plt.savefig("fig_scaling.png", dpi=220, bbox_inches="tight"); plt.close()

# Sekil 5.1 - T1/T2
t = np.linspace(0, 300, 400); T1, T2 = 100.0, 70.0
fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.0))
axs[0].plot(t, np.exp(-t/T1), "k-", lw=2.2, label="P(|1⟩) = exp(−t/T₁)")
axs[0].axvline(T1, ls="--", color="0.4"); axs[0].text(T1+6, 0.55, "T₁", color="k")
axs[0].set_title("(a) Enerji gevşemesi: |1⟩ → |0⟩"); axs[0].set_xlabel("t (μs)"); axs[0].set_ylabel("Uyarılmış durum olasılığı"); axs[0].legend(framealpha=1); axs[0].grid(alpha=.3, color="0.6")
axs[1].plot(t, np.exp(-t/T2)*np.cos(2*np.pi*t/40), "k-", lw=1.1, label="Ramsey sinyali")
axs[1].plot(t, np.exp(-t/T2), "k--", lw=1.8, label="Zarf: ±exp(−t/T₂)"); axs[1].plot(t, -np.exp(-t/T2), "k--", lw=1.8)
axs[1].axvline(T2, ls="--", color="0.4"); axs[1].text(T2+6, 0.8, "T₂", color="k")
axs[1].set_title("(b) Faz tutarlılığı kaybı"); axs[1].set_xlabel("t (μs)"); axs[1].set_ylabel("⟨σₓ⟩"); axs[1].legend(loc="upper right", framealpha=1); axs[1].grid(alpha=.3, color="0.6")
plt.tight_layout(); plt.savefig("fig_t1t2.png", dpi=220, bbox_inches="tight"); plt.close()

# Sekil 5.2 - Kanallarin Bloch kuresi kesitine etkisi
fig, axs = plt.subplots(1, 3, figsize=(11.5, 4.1))
th = np.linspace(0, 2*np.pi, 300); X, Z = np.cos(th), np.sin(th)
cases = [("(a) Depolarize kanal, p = 0,4", (1-0.4)*X, (1-0.4)*Z),
         ("(b) Faz sönümleme, λ = 0,6", np.sqrt(1-0.6)*X, Z),
         ("(c) Genlik sönümleme, γ = 0,5", np.sqrt(1-0.5)*X, (1-0.5)*Z + 0.5)]
for ax, (title, x2, z2) in zip(axs, cases):
    ax.plot(X, Z, color="0.7", lw=2.2, label="Giriş (saf durumlar)")
    ax.plot(x2, z2, "k-", lw=2.4, label="Çıkış durumları")
    ax.axhline(0, color="k", lw=0.5); ax.axvline(0, color="k", lw=0.5)
    ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.3, 1.3); ax.set_aspect("equal"); ax.set_title(title, fontsize=12)
    ax.set_xlabel("⟨σₓ⟩"); ax.set_ylabel("⟨σ_z⟩".replace("_z", "z")); ax.text(0.06, 1.08, "|0⟩", fontsize=11); ax.text(0.06, -1.2, "|1⟩", fontsize=11)
axs[0].legend(fontsize=10, loc="lower left", framealpha=1)
plt.tight_layout(); plt.savefig("fig_channels.png", dpi=220, bbox_inches="tight"); plt.close()
print("ok")
