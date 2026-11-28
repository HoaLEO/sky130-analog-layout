"""Pre- vs post-layout comparison for the current mirror -> ../docs/results_table.md + sim_pre_vs_post.png"""
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
def meas(p):
    t = open(f"{p}_meas.txt").read().split()
    return {k: float(v) for k, v in (x.split("=") for x in t[1:])}
pre, post = meas("pre"), meas("post")
rows = [("Iout at Vout = 0.9 V (Iref = 20 uA)", "iout", 1e6, "uA", 3),
        ("Output resistance (0.6-1.2 V)", "rout", 1e-3, "kOhm", 0),
        ("Vout where Iout = 0.98 x Iref", "vcomp", 1, "V", 3),
        ("Small-signal current-gain bandwidth f-3dB", "f3db", 1e-6, "MHz", 0),
        ("Step 10->20 uA: Iout rise time (10-90 %)", "trise", 1e12, "ps", 0),
        ("Step 10->20 uA: settle to 99 %", "tsettle", 1e12, "ps", 0)]
out = ["| Metric | Pre-layout | Post-layout (PEX) | Change |", "|---|---|---|---|"]
for name, k, sc, u, d in rows:
    a, b = pre[k]*sc, post[k]*sc
    out.append(f"| {name} | {a:.{d}f} {u} | {b:.{d}f} {u} | {100*(b-a)/abs(a):+.1f} % |")
try:
    mc = dict(x.split("=") for x in open("mc_result.txt").read().split()[1:])
    out.append(f"\nMonte-Carlo mismatch (200 runs, tt_mm): sigma(Iout)/Iout = **{float(mc['r1']):.2f} %** for L = 1 um "
               f"vs **{float(mc['r2']):.1f} %** for a minimum-length copy (L = 0.15 um, same W/L).")
except FileNotFoundError:
    pass
t = "\n".join(out); print(t); open("../docs/results_table.md", "w").write(t + "\n")
fig, ax = plt.subplots(1, 3, figsize=(14, 3.8))
for p, st in (("pre", "-"), ("post", "--")):
    d = np.loadtxt(f"{p}_dc.txt");   ax[0].plot(d[:, 0], d[:, 1]*1e6, st, label=p)
    a = np.loadtxt(f"{p}_ac.txt");   ax[1].semilogx(a[:, 0], a[:, 1], st, label=p)
    r = np.loadtxt(f"{p}_tran.txt"); ax[2].plot(r[:, 0]*1e9, r[:, 1]*1e6, st, label=p)
ax[0].set(xlabel="Vout [V]", ylabel="Iout [uA]", title="DC output characteristic", ylim=(0, 22))
ax[1].set(xlabel="f [Hz]", ylabel="|Iout/Iref| [dB]", title="Current gain (AC)", ylim=(-30, 3))
ax[2].set(xlabel="t [ns]", ylabel="Iout [uA]", title="Iref step 10 -> 20 uA", xlim=(0.8, 3))
for x in ax: x.grid(alpha=.3); x.legend()
fig.tight_layout(); fig.savefig("../docs/sim_pre_vs_post.png", dpi=130)
