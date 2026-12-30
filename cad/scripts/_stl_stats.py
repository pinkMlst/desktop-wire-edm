import trimesh,glob
for n in ["r3_11_power_box_base_x1","r3_12_power_box_lid_x1","r3_13_logic_box_base_x1","r3_14_logic_box_lid_x1","r3_17b_spool_riser_x1"]:
    m=trimesh.load("project files"%n); e=m.extents
    print(n,"|","%.1f x %.1f x %.1f"%tuple(e),"|",round(m.volume/1000,1),"cm3 wt",round(m.volume/1000*1.04*0.55,1),"bounds",m.bounds.round(1).tolist(),m.is_watertight)
