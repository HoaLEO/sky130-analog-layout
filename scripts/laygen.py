"""Tiny 'layout-as-code' helper: writes a Magic Tcl script made of rectangles.
Each rect = one box you could draw by hand in Magic. Units: microns.
Used for the current mirror and the OTA (the inverter Tcl was written directly)."""

REG = 0.48     # width of a source/drain region between two gates (contact 0.17 + 2 x 0.155)
CON = 0.17     # licon / mcon cut size
CX = 0.155     # contact offset from the region's left edge

class Layout:
    def __init__(self, cell):
        self.cell, self.lines, self.labels = cell, [], []
    def r(self, x1, y1, x2, y2, layer):
        x1, x2 = sorted((x1, x2)); y1, y2 = sorted((y1, y2))
        self.lines.append(f"box {x1:.3f}um {y1:.3f}um {x2:.3f}um {y2:.3f}um; paint {layer}")
    def comment(self, s):
        self.lines.append(f"# {s}")
    def label(self, x, y, name, layer):
        self.labels.append((x, y, name, layer))
    def tcl(self, ports):
        out = ["drc off", f"load {self.cell} -silent", "snap internal", "select top cell", "erase *"]
        out += self.lines
        for x, y, n, layer in self.labels:
            out.append(f"box {x:.3f}um {y:.3f}um {x:.3f}um {y:.3f}um; label {n} c {layer}")
        for i, n in enumerate(ports, 1):
            out.append(f"select clear; findlabel {n}; port make {i}")
        out += ["select clear", f"save {self.cell}", "quit -noprompt"]
        return "\n".join(out) + "\n"

class Row:
    """A row of fingers sharing one diffusion strip:  r0 |g0| r1 |g1| ... |g(n-1)| rn
    x0,y0 = lower-left of diffusion, W = finger width (diff height), L = gate length."""
    def __init__(self, lay, x0, y0, W, L, ngates, diff, dcon):
        self.lay, self.x0, self.y0, self.W, self.L, self.n = lay, x0, y0, W, L, ngates
        self.diff, self.dcon = diff, dcon
        self.width = (ngates + 1) * REG + ngates * L
        lay.comment(f"row of {ngates} gates: W={W} L={L} {diff}")
        lay.r(x0, y0, x0 + self.width, y0 + W, diff)
        for k in range(ngates + 1):                      # S/D contacts (Magic arrays the cuts)
            cx = self.cx(k)
            lay.r(cx, y0 + 0.06, cx + CON, y0 + W - 0.06, dcon)
    def rx(self, k):   # left edge of region k
        return self.x0 + k * (REG + self.L)
    def cx(self, k):   # left edge of contact in region k
        return self.rx(k) + CX
    def gx(self, k):   # left edge of gate k
        return self.rx(k) + REG
    def gate(self, k, ylo=None, yhi=None):
        """poly for gate k; by default 0.13 um endcap past the diffusion"""
        ylo = self.y0 - 0.13 if ylo is None else ylo
        yhi = self.y0 + self.W + 0.13 if yhi is None else yhi
        self.lay.r(self.gx(k), ylo, self.gx(k) + self.L, yhi, "poly")
    def strap(self, k, ylo=None, yhi=None):
        """li1 strap on region k's contact; li must overlap licon by >=0.08 um in one direction (li.5)"""
        ylo = self.y0 - 0.02 if ylo is None else ylo
        yhi = self.y0 + self.W + 0.02 if yhi is None else yhi
        self.lay.r(self.cx(k), ylo, self.cx(k) + CON, yhi, "li")

def mcon(lay, x, ymid):
    """li->met1 via at contact column x (left edge), centred on ymid"""
    lay.r(x, ymid - CON / 2, x + CON, ymid + CON / 2, "mcon")

def pcon(lay, x, ymid):
    """poly->li contact (licon on poly) + li landing pad"""
    lay.r(x, ymid - CON / 2, x + CON, ymid + CON / 2, "pcontact")
    lay.r(x, ymid - CON / 2 - 0.08, x + CON, ymid + CON / 2 + 0.08, "li")
