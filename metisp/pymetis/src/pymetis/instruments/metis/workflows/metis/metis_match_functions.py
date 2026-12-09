def match_tech_raw(ref, f):
    # ref = the file requesting the association (e.g. the raw science frame)
    # f   = the candidate file to associate (e.g. the persistence frame)
    return f['pro.tech'] == ref['dpr.tech']
