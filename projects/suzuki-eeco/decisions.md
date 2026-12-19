# Decisions

## Geometry
Model length 120 mm; width 49 mm; roof height above floor 49 mm; total height 56.8 mm including tires. Shared side profile (x,z), mm: (0,0), (0,25), (15,32), (32,49), (120,49), (120,0). Wheels centers x=23,100, z=2; radius=9.8; wheelbase=77; front/rear overhangs=23/20. Panel lengths from profile: 25, sqrt(274), sqrt(578), 88, 49; common width 49. Floor 120 x 49.

## Simplifications
Planar bonnet/windshield, vertical rear, printed integral wheels and mirrors, no functional suspension. Cargo variant as rear reference; no colored stripes. 4 mm side tabs with tapered ends; floor tabs 5 mm.

## Layout
A4 landscape, roof-centred unified body net with separate floor, cut/fold legend and 50 mm calibration bar. Rebuild using `make_eeco.py` (reportlab, PyMuPDF); outputs in output/pdf relative to current directory.
