"""Write the JMJD5 figure (HTML, 1200x630) to the path given; render with headless Chrome.

Peak heights were measured from the pixels of Figure 3G, Khan et al., Cell Reports 2026
(baseline row 197; 3530 at x=3, 43.7 px per 10 m/z units). Not redrawn by eye.
"""
import sys
PX = {59: 6, 64: 10, 68: 10, 72: 7, 77: 4, 81: 2, 129: 66, 133: 132, 138: 138, 142: 99, 147: 54, 151: 25, 155: 10, 160: 4, 164: 1}
NAVY, MAG, GREY = "#0b1f4b", "#e0115f", "#5b6780"
X0, X1, LO, HI, BASE, TOP = 70, 1130, 3536, 3572, 432, 222
mz = lambda p: 3530 + (p - 3) / 4.37
X = lambda m: X0 + (m - LO) / (HI - LO) * (X1 - X0)
Y = lambda h: BASE - h / 138 * (BASE - TOP)
o = []
t = lambda x, y, s, size=20, fill=NAVY, w=400, a="start": o.append(f'<text x="{x:.1f}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{a}">{s}</text>')
t(70, 78, "Heavier by one oxygen atom", 42, NAVY, 700)
t(70, 114, "A fragment of ISY1 after one hour with purified JMJD5", 22, GREY)
for p, h in PX.items():
    x = X(mz(p)); o.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{BASE}" y2="{Y(h):.1f}" stroke="{NAVY if p < 100 else MAG}" stroke-width="6"/>')
o.append(f'<line x1="{X0}" x2="{X1}" y1="{BASE}" y2="{BASE}" stroke="{NAVY}" stroke-width="2"/>')
for m in (3540, 3550, 3560, 3570):
    o.append(f'<line x1="{X(m):.1f}" x2="{X(m):.1f}" y1="{BASE}" y2="{BASE+7}" stroke="{NAVY}" stroke-width="2"/>'); t(X(m), BASE + 28, f"{m} Da" if m == 3570 else m, 17, GREY, 400, "middle")
a, b = X(mz(68)), X(mz(138))
t(a, 402, "ISY1", 24, NAVY, 700, "middle")
t(b + 62, 250, "ISY1 + O", 24, MAG, 700)
t(b + 62, 278, "hydroxylated at arginine 3", 18, GREY)
o.append(f'<path d="M{a:.1f} 374V188H{b:.1f}V210" fill="none" stroke="{GREY}" stroke-width="1.5"/>')
t((a + b) / 2, 178, "+15.99 Da", 22, NAVY, 500, "middle")
o.append('<line x1="70" x2="1130" y1="492" y2="492" stroke="#dde2ec"/>')
steps = [("JMJD5", "adds the oxygen", 70), ("ISY1", "can now bind PRMT6", 345), ("PRMT6", "is kept in check", 635), ("Histone methylation", "stays lower", 890)]
for i, (n, d, x) in enumerate(steps):
    t(x, 536, n, 24, NAVY, 700); t(x, 564, d, 18, GREY)
    if i: o.append(f'<path d="M{x-58} 528h34m-9 -7l9 7l-9 7" fill="none" stroke="{MAG}" stroke-width="2.5"/>')
t(70, 608, "Data: Khan, Chutoe et al., Cell Reports 2026, Figure 3G. In vitro assay with the Schofield group, Oxford.", 15, GREY)
open(sys.argv[1], "w", encoding="utf-8").write('<!DOCTYPE html><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Red+Hat+Text:wght@400;500;700&display=swap" rel="stylesheet"><style>body{margin:0;background:#fff}text{font-family:"Red Hat Text",Arial,sans-serif}svg{display:block}</style><svg width="1200" height="630">' + "".join(o) + "</svg>")
