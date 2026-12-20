# dict.fromkeys creates a dictionary, **dict.fromkeys allows for the combination multiple dictionaries to exist within one central dictionary

DVLA_Regions = {
    # Anglia
    **dict.fromkeys(["AA", "AB", "AC", "AD", "AE", "AF", "AG", "AH", "AJ", "AK", "AL", "AM", "AN"], "Peterborough"),
    **dict.fromkeys(["AO", "AP", "AR", "AS", "AT", "AU"], "Norwich"),
    **dict.fromkeys(["AV", "AW", "AX", "AY"], "Ipswich"),

    # Birmingham
    **dict.fromkeys(["BA", "BB", "BC", "BD", "BE", "BF", "BG", "BH", "BJ", "BK", "BL", "BM", "BN", "BO", "BP", "BR", "BS", "BT", "BU", "BV", "BW", "BX", "BY"], "Birmingham"),

    # Cymru
    **dict.fromkeys(["CA", "CB", "CC", "CD", "CE", "CF", "CG", "CH", "CJ", "CK", "CL", "CM", "CN", "CO"], "Cardiff"),
    **dict.fromkeys(["CP", "CR", "CS", "CT", "CU", "CV"], "Swansea"),
    **dict.fromkeys(["CW", "CX", "CY"], "Bangor"),

    # Deeside to Shrewsbury
    **dict.fromkeys(["DA", "DB", "DC", "DD", "DE", "DF", "DG", "DH", "DJ", "DK"], "Chester"),
    **dict.fromkeys(["DL", "DM", "DN", "DO", "DP", "DR", "DS", "DT", "DU", "DV", "DW", "DX", "DY"], "Shrewsbury"),

    # Essex
    **dict.fromkeys(["EA", "EB", "EC", "ED", "EE", "EF", "EG", "EH", "EJ", "EK", "EL", "EM", "EN", "EO", "EP", "ER", "ES", "ET", "EU", "EV", "EW", "EX", "EY"], "Chelmsford"),

    # Forest and Fens
    **dict.fromkeys(["FA", "FB", "FC", "FD", "FE", "FF", "FG", "FH", "FJ", "FK", "FL", "FM", "FN", "FP"], "Nottingham"),
    **dict.fromkeys(["FR", "FS", "FT", "FU", "FV", "FW", "FX", "FY"], "Lincoln"),

    # Garden of England
    **dict.fromkeys(["GA", "GB", "GC", "GD", "GE", "GF", "GG", "GH", "GJ", "GK", "GL", "GM", "GN", "GO"], "Maidstone"),
    **dict.fromkeys(["GP", "GR", "GS", "GT", "GU", "GV", "GW", "GX", "GY"], "Brighton"),

    # Hampshire and Dorset
    **dict.fromkeys(["HA", "HB", "HC", "HD", "HE", "HF", "HG", "HH", "HJ"], "Bournemouth"),
    **dict.fromkeys(["HK", "HL", "HM", "HN", "HO", "HP", "HR", "HS", "HT", "HU", "HV", "HX", "HY"], "Portsmouth"),
    "HW": "Isle of Wight",

    # Borehamwood and Northampton
    **dict.fromkeys(["KA", "KB", "KC", "KD", "KE", "KF", "KG", "KH", "KJ", "KK", "KL"], "Borehamwood"),
    **dict.fromkeys(["KM", "KN", "KO", "KP", "KR", "KS", "KT", "KU", "KV", "KW", "KX", "KY"], "Northampton"),

    # London
    **dict.fromkeys(["LA", "LB", "LC", "LD", "LE", "LF", "LG", "LH", "LJ"], "Wimbledon"),
    **dict.fromkeys(["LK", "LL", "LM", "LN", "LO", "LP", "LR", "LS", "LT"], "Borehamwood"),
    **dict.fromkeys(["LU", "LV", "LW", "LX", "LY"], "Sidcup"),

    # Manchester and Merseyside
    **dict.fromkeys(["MA", "MB", "MC", "MD", "ME", "MF", "MG", "MH", "MJ", "MK", "ML", "MM", "MO", "MP", "MR", "MS", "MT", "MU", "MV", "MW", "MX", "MY"], "Manchester"),

    # North
    **dict.fromkeys(["NA", "NB", "NC", "ND", "NE", "NG", "NH", "NJ", "NK", "NL", "NM", "NN", "NO"], "Newcastle"),
    **dict.fromkeys(["NP", "NR", "NS", "NT", "NU", "NV", "NW", "NX", "NY"], "Stockton"),

    # Oxford
    **dict.fromkeys(["OA", "OB", "OC", "OD", "OE", "OF", "OG", "OH", "OJ", "OK", "OL", "OM", "ON", "OO", "OP", "OR", "OS", "OT", "OU", "OV", "OW", "OX", "OY"], "Oxford"),

    # Preston
    **dict.fromkeys(["PA", "PB", "PC", "PD", "PE", "PF", "PG", "PH", "PJ", "PK", "PL", "PM", "PN", "PO", "PP", "PR", "PS", "PT"], "Preston"),
    **dict.fromkeys(["PU", "PV", "PW", "PX", "PY"], "Carlisle"),

    # Reading
    **dict.fromkeys(["RA", "RB", "RC", "RD", "RE", "RF", "RG", "RH", "RJ", "RK", "RL", "RM", "RN", "RO", "RP", "RR", "RS", "RT", "RU", "RV", "RW", "RX", "RY"], "Theale"),

    # Scotland
    **dict.fromkeys(["SA", "SB", "SC", "SD", "SE", "SF", "SG", "SH", "SJ"], "Glasgow"),
    **dict.fromkeys(["SK", "SL", "SM", "SN", "SO"], "Edinburgh"),
    **dict.fromkeys(["SP", "SR", "SS", "ST"], "Dundee"),
    **dict.fromkeys(["SU", "SV", "SW"], "Aberdeen"),
    **dict.fromkeys(["SX", "SY"], "Inverness"),

    # Severn Valley
    **dict.fromkeys(["VA", "VB", "VC", "VD", "VE", "VF", "VG", "VH", "VJ", "VK", "VL", "VM", "VN", "VO", "VP", "VR", "VS", "VT", "VU", "VV", "VW", "VX", "VY"], "Worcester"),

    # West of England
    **dict.fromkeys(["WA", "WB", "WC", "WD", "WE", "WF", "WG", "WH", "WJ"], "Exeter"),
    **dict.fromkeys(["WK", "WL"], "Truro"),
    **dict.fromkeys(["WM", "WN", "WO", "WP", "WR", "WS", "WT", "WU", "WV", "WW", "WX", "WY"], "Bristol"),

    # Yorkshire
    **dict.fromkeys(["YA", "YB", "YC", "YD", "YE", "YF", "YG", "YH", "YJ", "YK", "YL"], "Leeds"),
    **dict.fromkeys(["YM", "YN", "YO", "YP", "YR", "YS", "YT", "YV"], "Sheffield"),
    **dict.fromkeys(["YU", "YW", "YX", "YY"], "Beverley")
}

if __name__ == "__main__":  # Only prints the dvla_regions when this file is run directly
    print(DVLA_Regions)
