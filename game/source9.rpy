define coeffs9 = [
    {'appearance': 2, 'charisma': 2, 'erotic_dance': 2, 'pole_dance': 2, 'heels': 2, 'service': 1, 'modeling': 1, 'inhib': 1, 'chess': -2, 'intelligence': -2, 'perception': -1, 'spirit': -1, 'computer': -1, 'observation': -1, 'sewing': -1},
    {'appearance': 2, 'charisma': 1, 'disposition': 1, 'modeling': 1, 'dancing': 1, 'people_skills': 1, 'cheerleading': 1, 'persuasion': 1, 'computer': 1, 'makeup': 1, 'sports': 1, 'revealing_sports': 1, 'combat': -2, 'spirit': -1, 'strength': -1, 'artistic': -1, 'music': -1},
    {'intelligence': 2, 'chess': 2, 'computer': 1, 'observation': 1, 'sewing': 1, 'cleaning': 1, 'appearance': -2, 'erotic_dance': -2, 'pole_dance': -2, 'charisma': -1, 'heels': -1, 'makeup': -1, 'songwriting': -1, 'performance': -1, 'inhib': -1, 'revealing_sports': -1},
    {'spirit': 1, 'strength': 2, 'combat': 2, 'music': 1, 'appearance': -4, 'modeling': -2, 'charisma': -1, 'dancing': -1, 'service': -1, 'heels': -1, 'computer': -1, 'makeup': -1, 'cleaning': -1},
    {'spirit': 1, 'perception': 1, 'artistic': 1, 'makeup': 1, 'songwriting': 1, 'performance': 1, 'charisma': -1, 'disposition': -1, 'people_skills': -1, 'cheerleading': -1, 'persuasion': -1, 'sports': -1, 'revealing_sports': -1},
    {'appearance': 2, 'charisma': 2, 'erotic_dance': 3, 'pole_dance': 3, 'persuasion': 2, 'heels': 2, 'inhib': 2, 'service': 1, 'modeling': 1, 'spirit': -2, 'intelligence': -1, 'chess': -2, 'cleaning': -1, 'observation': -1},
    {'strength': 2, 'sports': 3, 'revealing_sports': 2, 'dancing': 2, 'spirit': 1, 'appearance': 1, 'makeup': -1, 'heels': -2, 'chess': -1},
    {'intelligence': 3, 'computer': 2, 'persuasion': 2, 'people_skills': 2, 'disposition': 1, 'appearance': 1, 'observation': 1, 'erotic_dance': -2, 'pole_dance': -2, 'combat': -1},
    {'appearance': 2, 'charisma': 3, 'persuasion': 3, 'spirit': 2, 'heels': 2, 'inhib': 2, 'disposition': 1, 'erotic_dance': 1, 'cleaning': -2, 'service': -1},
    {'charisma': 2, 'artistic': 2, 'music': 2, 'performance': 2, 'computer': 1, 'makeup': 1, 'songwriting': 1, 'people_skills': 1, 'cleaning': -1, 'chess': -1},
]
define links9 = {'stren': ['strength'], 'intel': ['intelligence'], 'sprt': ['spirit'], 'chrsm': ['charisma'], 'prcptn': ['perception'], 'jab': ['combat'], 'punch': ['combat'], 'kick': ['combat'], 'def': ['combat'], 'shoot': ['combat'], 'vokal': ['music'], 'sewng': ['sewing'], 'instrmusic': ['music'], 'artskls': ['artistic'], 'danc': ['dancing'], 'dancero': ['erotic_dance'], 'dancpol': ['pole_dance'], 'chess': ['chess'], 'humint': ['people_skills'], 'persuas': ['people_skills', 'persuasion'], 'run': ['sports'], 'vball_block': ['revealing_sports'], 'vball_rec': ['revealing_sports'], 'vball_serve': ['revealing_sports'], 'vball_set': ['revealing_sports'], 'vball_spike': ['revealing_sports'], 'icesktng': ['revealing_sports'], 'wrstlng': ['combat'], 'ftbll': ['sports'], 'bkbll': ['sports'], 'makupskl': ['makeup'], 'compskl': ['computer'], 'comphckng': ['computer'], 'servng': ['service'], 'cleaning': ['cleaning'], 'mdlng': ['modeling'], 'heels': ['heels'], 'inhib': ['inhib'], 'perform': ['performance'], 'cheer': ['cheerleading'], 'musicprod': ['music'], 'songwrit': ['songwriting']}
init python:
    def state9(v):
        rows=[]
        temp_gs={}
        temp_gs['is_student'] = v.get('start_type_loc',0) == 'sg' and v.get('gschoolVars_school_diploma',0) == 0 and v.get('kanikuli',0) == 0
        temp_gs['school_hrs'] = temp_gs['is_student'] and v.get('week',0) < 6 and v.get('hour',0) >= 8 and v.get('hour',0) < 15 and v.get('gschoolVars_last_attendance',0) == v.get('daystart',0)
        temp_gs['pierce_private'] = v.get('pcs_piercings_nipples',0) > 0 or v.get('pcs_piercings_pussy',0) > 0
        temp_gs['pierce_facial'] = v.get('pcs_piercings_brow',0) > 0 or v.get('pcs_piercings_nose',0) > 0 or v.get('pcs_piercings_lip',0) > 0 or v.get('pcs_piercings_tongue',0) > 0
        temp_gs['pierce_body'] = temp_gs['pierce_facial'] != 0 or v.get('pcs_piercings_navel',0) > 0
        temp_gs['pierce_non_ear'] = temp_gs['pierce_body'] != 0 or temp_gs['pierce_private'] != 0
        temp_gs['tattoo_any'] = v.get('pcs_tattoos_any',0) > 0
        temp_gs['tattoo_private'] = v.get('pcs_tattoos_breast',0) > 0 or v.get('pcs_tattoos_under',0) > 0 or v.get('pcs_tattoos_tramp',0) > 0 or v.get('pcs_tattoos_ass',0) > 0 or v.get('pcs_tattoos_pussy',0) > 0
        temp_gs['tattoo_visible'] = v.get('pcs_tattoos_face',0) > 0 or v.get('pcs_tattoos_lip',0) > 0 or v.get('pcs_tattoos_neck',0) > 0 or v.get('pcs_tattoos_back',0) > 0 or v.get('pcs_tattoos_shoulder',0) > 0 or v.get('pcs_tattoos_chest',0) > 0 or v.get('pcs_tattoos_side',0) > 0 or v.get('pcs_tattoos_belly',0) > 0 or v.get('pcs_tattoos_arm',0) > 0 or v.get('pcs_tattoos_wrist',0) > 0 or v.get('pcs_tattoos_hand',0) > 0 or v.get('pcs_tattoos_leg',0) > 0 or v.get('pcs_tattoos_ankle',0) > 0
        n_arch = 10
        t=[0]*n_arch
        if v.get('clothingworntype',0) != 'nude' and v.get('PCloSwim',0) == 0:
            if v.get('PCloBimbo',0) == 1: t[0] += 4
            if v.get('PCloPrep',0) == 1: t[1] += 4
            if v.get('PCloPrude',0) == 1: t[2] += 6
            if v.get('PCloPunk',0) == 1: t[3] += 4
            if v.get('PCloGoth',0) == 1: t[4] += 6
            if v.get('PCloSlut',0) == 1: t[5] += 6; t[2] -= 4
            if v.get('PCloSport',0) == 1:
                t[6] += 6
                if v.get('PCloGoth',0) == 0: t[4] -= 2
            if v.get('PCloCareer',0) == 1 or v.get('PCloOffice',0) == 1:
                t[7] += 6; t[1] += 2; t[3] -= 2
            if v.get('PCloDomina',0) == 1:
                t[8] += 6; t[2] -= 2
            if v.get('PCloAlt',0) == 1:
                t[9] += 6; t[1] -= 2
            if v.get('PCloStyle',0) == 2:
                t[3] += 2; t[9] += 1; t[1] -= 2
            elif v.get('PCloStyle',0) == 3:
                t[1] += 2; t[7] += 1
            elif v.get('PCloStyle',0) == 4:
                t[0] += 2; t[2] -= 2; t[5] += 2
            elif v.get('PCloStyle',0) == 5:
                t[0] -= 2
            if v.get('PCloStrip',0) == 1:
                t[2] -= 2; t[5] += 4; t[8] += 2
            elif v.get('PCloSchool',0) == 1:
                if temp_gs['school_hrs'] == 0: t[2] += 2; t[3] -= 2
                if v.get('PCloGoth',0) == 0: t[4] -= 2
            if v.get('PCloInhibit',0) <= 5:
                t[2] += 4; t[0] -= 2; t[5] -= 2
            elif v.get('PCloInhibit',0) <= 10:
                t[2] += 2; t[0] -= 2
            elif v.get('PCloInhibit',0) >= 40:
                t[2] -= 6; t[0] += 2; t[5] += 4; t[8] += 2
            elif v.get('PCloInhibit',0) >= 30:
                t[2] -= 4; t[5] += 2; t[8] += 1
            elif v.get('PCloInhibit',0) >= 20:
                t[2] -= 2
            if v.get('PLingProvocative',0) == 1:
                t[5] += 2; t[2] -= 1
            if v.get('PLingDomina',0) == 1:
                t[8] += 2
            if v.get('PLingSport',0) == 1:
                t[6] += 1
            if v.get('PStockingProvocative',0) == 1:
                t[5] += 2; t[0] += 1; t[2] -= 1
            if v.get('PStockingCareer',0) == 1:
                t[7] += 2
            if v.get('PStockingDomina',0) == 1:
                t[8] += 2
            if v.get('PStockingAlt',0) == 1:
                t[9] += 2
            if v.get('PCloQuality',0) >= 5:
                t[1] += 2; t[7] += 2; t[8] += 1
            elif v.get('PCloQuality',0) <= 2:
                t[1] -= 4; t[7] -= 2
            elif v.get('PCloQuality',0) <= 3:
                t[1] -= 2
            if v.get('PCloMaxStrength',0) > 0:
                if v.get('PCloStrength',0) * 100 // v.get('PCloMaxStrength',0) < 25:
                    t[1] -= 4
                elif v.get('PCloStrength',0) * 100 // v.get('PCloMaxStrength',0) < 60:
                    t[1] -= 2
            if v.get('PCloPrice',0) >= 5000: t[1] += 2; t[7] += 2; t[3] -= 2
            rows.append(('clothing',list(t)))
            t=[0]*n_arch
        if v.get('shoeworntype',0) != 'none' and v.get('shoeworntype',0) != '':
            if v.get('PShoBimbo',0) == 1: t[0] += 4
            if v.get('PShoPrep',0) == 1: t[1] += 4
            if v.get('PShoPrude',0) == 1: t[2] += 4
            if v.get('PShoPunk',0) == 1: t[3] += 4
            if v.get('PShoGoth',0) == 1: t[4] += 6
            if v.get('PShoSlut',0) == 1: t[5] += 4
            if v.get('PShoSport',0) == 1: t[6] += 4
            if v.get('PShoCareer',0) == 1: t[7] += 4
            if v.get('PShoDomina',0) == 1: t[8] += 4
            if v.get('PShoAlt',0) == 1: t[9] += 4
            if v.get('PShoHeels',0) >= 5: t[0] += 2; t[5] += 2; t[8] += 2
            if v.get('PShoQuality',0) >= 5: t[1] += 2; t[7] += 1
            if v.get('PShoStyle',0) == 1: t[3] += 2
            if v.get('PShoStyle2',0) == 1: t[2] -= 2
            rows.append(('shoes',list(t)))
            t=[0]*n_arch
        if v.get('pcs_makeup',0) == 0:
            t[3] += 4
        elif v.get('pcs_makeup',0) == 1:
            t[2] += 2; t[3] += 2; t[6] += 2
        elif v.get('pcs_makeup',0) == 2:
            t[2] += 2; t[7] += 2
        elif v.get('pcs_makeup',0) == 3 or v.get('pcs_makeup',0) == 5:
            t[1] += 2; t[7] += 2; t[8] += 1
        elif v.get('pcs_makeup',0) == 4:
            t[8] += 3; t[9] += 2
        elif v.get('pcs_makeup',0) == 6:
            t[0] += 4; t[5] += 2
        elif v.get('pcs_makeup',0) == 7:
            t[4] += 6; t[9] += 2
        rows.append(('makeup',list(t)))
        t=[0]*n_arch
        if v.get('short_hair') or ('pcs_hairlng' in v and v.get('pcs_hairlng',0) <= 30): t[3] += 2; t[6] += 1; t[0] -= 2
        if 'pcs_haircol' in v and v.get('pcs_haircol',0) >= 5: t[3] += 2; t[4] += 2; t[9] += 2
        if 'pcs_haircol' in v and v.get('pcs_haircol',0) == 0:
            if v.get('nathcol',0) != 0: t[4] += 2; t[8] += 1
        elif 'pcs_haircol' in v and v.get('pcs_haircol',0) == 3:
            if v.get('nathcol',0) != 3: t[0] += 2
        elif 'pcs_haircol' in v and v.get('pcs_haircol',0) >= 11 and v.get('pcs_haircol',0) <= 13:
            t[0] += 2
        elif 'pcs_haircol' in v and v.get('pcs_haircol',0) >= 14 and v.get('pcs_haircol',0) <= 16:
            t[4] += 2; t[9] += 1
        elif 'pcs_haircol' in v and v.get('pcs_haircol',0) == 18 or v.get('pcs_haircol',0) == 19:
            t[4] += 2; t[9] += 1
        if 'pcs_pubes' in v and v.get('pcs_pubes',0) <= 3: t[0] += 2; t[5] += 1
        if v.get('pcs_leghair',0) > 6: t[0] -= 2; t[5] -= 2
        rows.append(('hair',list(t)))
        t=[0]*n_arch
        if temp_gs['pierce_non_ear']: t[2] -= 1
        if temp_gs['pierce_body']: t[3] += 1; t[9] += 1
        if temp_gs['pierce_facial']: t[4] += 1; t[9] += 1
        if temp_gs['pierce_private']: t[0] += 1; t[2] -= 1; t[5] += 2; t[8] += 1
        if temp_gs['tattoo_visible']: t[4] += 1; t[3] += 1; t[9] += 1
        if temp_gs['tattoo_private']: t[0] += 1; t[2] -= 1; t[5] += 2; t[8] += 1
        rows.append(('body_mods',list(t)))
        t=[0]*n_arch
        if v.get('bodyVars_bust_silicone',0) > 0: t[0] += 4; t[2] -= 6; t[5] += 2
        if v.get('bodyVars_butt_silicone',0) > 0: t[0] += 4; t[2] -= 4; t[5] += 2
        if v.get('glass',0) == 1: t[1] -= 2; t[7] += 1
        if v.get('glass',0) != 0: t[3] -= 2
        if v.get('pcs_brace',0) == 1: t[3] -= 2
        rows.append(('body',list(t)))
        t=[0]*n_arch
        if temp_gs['is_student']:
            if v.get('grupTipe',0) == 1:
                t[0] += 1; t[1] += 1; t[4] -= 1
            elif v.get('grupTipe',0) == 2:
                t[1] += 1; t[6] += 1; t[4] -= 1
            elif v.get('grupTipe',0) == 3:
                t[2] += 1; t[7] += 1; t[1] -= 1
                t[3] -= 1; t[4] -= 1; t[5] -= 1
            elif v.get('grupTipe',0) == 4:
                t[3] += 1; t[9] += 1; t[2] -= 1
            elif v.get('grupTipe',0) == 5:
                t[4] += 1; t[9] += 1; t[0] -= 1
            if v.get('chess_rank',0) >= 4: t[2] += 1; t[7] += 1; t[0] -= 1
            if v.get('cheerleadingQW_quest_stage',0) >= 2: t[1] += 1; t[6] += 1; t[3] -= 1; t[4] -= 1
            rows.append(('social',list(t)))
            t=[0]*n_arch
        if v.get('alko',0) >= 4: t[3] += 2; t[2] -= 2; t[5] += 1
        if v.get('drugVars_aphrodisiac_timer',0) > 0: t[0] += 2; t[2] -= 2; t[5] += 3
        if v.get('drugVars_weed_high',0) > 0: t[3] += 1; t[4] += 1; t[9] += 1; t[2] -= 1
        if v.get('drugVars_amphetamine_high',0) > 0: t[3] += 2; t[2] -= 1
        if v.get('drugVars_heroin_high',0) > 0: t[4] += 2; t[3] += 1; t[2] -= 3
        rows.append(('drugs',list(t)))
        return rows
