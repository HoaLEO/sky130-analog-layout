# KLayout batch script: render a GDS to PNG using the SKY130 layer colours.
# klayout -b -rd gds=cell.gds -rd lyp=$PDK_ROOT/sky130A/libs.tech/klayout/tech/sky130A.lyp -rd out=cell.png -r snapshot.py
import pya
lv = pya.LayoutView()
lv.set_config("background-color", "#ffffff")
lv.set_config("grid-visible", "false")
lv.set_config("text-visible", "true")
lv.set_config("default-text-size", "0.15")
lv.load_layout(gds, 0)
lv.load_layer_props(lyp)
lv.max_hier()
lv.zoom_fit()
lv.save_image(out, 900, 1100)
