import scene_rev3 as S, numpy as np
sc = S.build("plate")
for n in ("p11","p12","p13","p14","p15","gus_L","gus_R","res50w","res_standoffs","psu_body","uno_pcb","shield_term","a4988_x","a4988_y","col_L","col_R","beam"):
    it = sc[n]; print(n, np.round(it.bb,1).tolist())
