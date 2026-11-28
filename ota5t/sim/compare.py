"""Pre- vs post-layout comparison for the 5T OTA -> ../docs/results_table.md + sim_pre_vs_post.png"""
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
def meas(p):
    t = open(f"{p}_meas.txt").read().split()
    return {k: (float(v) if v else None) for k, v in (x.split("=") for x in t[1:])}
pre, post = meas("pre"), meas("post")
rows = [("DC open-loop gain A0", "a0", 1, "dB", 1), ("Unity-gain frequency GBW", "gbw", 1e-6, "MHz", 1),
        ("Phase margin (CL = 200 fF)", "pm", 1, "deg", 1), ("CMRR at 10 Hz", "cmrr", 1, "dB", 1),
        ("Slew rate (buffer, 20-80 %)", "sr", 1, "V/us", 1), ("Settling to 1 % (0.4 V step)", "tset", 1e9, "ns", 2),
        ("Tail node voltage (M5 VDS)", "vtail", 1, "V", 3)]
out = ["| Metric | Pre-layout | Post-layout (PEX) | Change |", "|---|---|---|---|"]
for n, k, sc, u, d in rows:
    if post[k] is None:   # e.g. internal node renamed by resistance extraction (tail -> tail.t0 ...)
        out.append(f"| {n} | {pre[k]*sc:.{d}f} {u} | n/a | |"); continue
    a, b = pre[k]*sc, post[k]*sc
    out.append(f"| {n} | {a:.{d}f} {u} | {b:.{d}f} {u} | {100*(b-a)/abs(a):+.1f} % |")
t = "\n".join(out); print(t); open("../docs/results_table.md", "w").write(t + "\n")
fig, ax = plt.subplots(1, 3, figsize=(15, 3.8))
for p, st in (("pre", "-"), ("post", "--")):
    a = np.loadtxt(f"{p}_ac.txt")
    ax[0].semilogx(a[:, 0], a[:, 1], st, label=p); ax[1].semilogx(a[:, 0], a[:, 2], st, label=p)
    r = np.loadtxt(f"{p}_tran.txt"); ax[2].plot(r[:, 0]*1e9, r[:, 2], st, label=f"out ({p})")
ax[2].plot(r[:, 0]*1e9, r[:, 1], ":", color="gray", label="in")
ax[0].set(xlabel="f [Hz]", ylabel="gain [dB]", title="Open-loop gain")
ax[1].set(xlabel="f [Hz]", ylabel="phase [deg]", title="Open-loop phase")
ax[2].set(xlabel="t [ns]", ylabel="V", title="Unity-gain buffer, 0.4 V step", xlim=(1.5, 14))
for x in ax: x.grid(alpha=.3); x.legend()
fig.tight_layout(); fig.savefig("../docs/sim_pre_vs_post.png", dpi=130)
