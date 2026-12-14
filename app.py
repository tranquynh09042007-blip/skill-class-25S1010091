def dang_ky(ma_lop, ma_sv):
    for c in lop:
        if c["ma"] == ma_lop:
            if len(c["ds_sv"]) >= c["si_so"] or ma_sv in c["ds_sv"]:
                return False
            c["ds_sv"].append(ma_sv)
            return True
    return False