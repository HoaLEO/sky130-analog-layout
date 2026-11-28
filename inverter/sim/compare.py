"""Compare pre-layout (schematic) vs post-layout (PEX) simulation results.
Reads pre_meas.txt / post_meas.txt written by ngspice, prints a table,
and saves plots to ../docs/ (VTC and transient overlay)."""
import os, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

def meas(prefix):
    line = open(f"{prefix}_meas.txt").read().split()
    return {k: float(v) for k, v in (t.split("=") for t in line[1:])}

pre, post = meas("pre"), meas("post")
rows = [("Switching threshold VM", "vm", 1, "V"),
        ("Peak DC gain", "gain", 1, "V/V"),
        ("tpHL (in rise -> out fall)", "tphl", 1e12, "ps"),
        ("tpLH (in fall -> out rise)", "tplh", 1e12, "ps"),
        ("Fall time 90-10 %", "tfall", 1e12, "ps"),
        ("Rise time 10-90 %", "trise", 1e12, "ps"),
        ("Avg supply current", "iavg", -1e6, "uA")]
out = ["| Metric | Pre-layout | Post-layout (PEX) | Change |",
       "|---|---|---|---|"]
for name, k, sc, unit in rows:
    a, b = pre[k] * sc, post[k] * sc
    out.append(f"| {name} | {a:.3f} {unit} | {b:.3f} {unit} | {100*(b-a)/abs(a):+.1f} % |")
tpd_a = (pre["tphl"] + pre["tplh"]) / 2e-12
tpd_b = (post["tphl"] + post["tplh"]) / 2e-12
out.append(f"| tpd = (tpHL+tpLH)/2 | {tpd_a:.2f} ps | {tpd_b:.2f} ps | {100*(tpd_b-tpd_a)/tpd_a:+.1f} % |")
table = "\n".join(out)
print(table)
os.makedirs("../docs", exist_ok=True)
open("../docs/results_table.md", "w").write(table + "\n")

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
for p, st in (("pre", "-"), ("post", "--")):
    d = np.loadtxt(f"{p}_vtc.txt")
    ax[0].plot(d[:, 0], d[:, 1], st, label=p + "-layout")
    t = np.loadtxt(f"{p}_tran.txt")
    ax[1].plot(t[:, 0] * 1e9, t[:, 2], st, label=f"out ({p}-layout)")
ax[1].plot(t[:, 0] * 1e9, t[:, 1], ":", color="gray", label="in")
ax[0].plot([0, 1.8], [0, 1.8], ":", color="gray")
ax[0].set(xlabel="Vin [V]", ylabel="Vout [V]", title="Voltage transfer curve (VTC)")
ax[1].set(xlabel="time [ns]", ylabel="V", title="Transient, Cload = 5 fF", xlim=(2.0, 3.6))
for a in ax: a.grid(alpha=.3); a.legend()
fig.tight_layout(); fig.savefig("../docs/sim_pre_vs_post.png", dpi=130)
print("saved ../docs/sim_pre_vs_post.png and ../docs/results_table.md")
