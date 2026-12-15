def match_tech_raw(ref, f):
    # ref = the file requesting the association (e.g. the raw science frame)
    # f   = the candidate file to associate (e.g. the persistence frame)
    # Match on band/detector only (last token, e.g. "LSS,N" -> "N"), since persistence is per detector
    return f['pro.tech'].split(',')[-1] == ref['dpr.tech'].split(',')[-1]
