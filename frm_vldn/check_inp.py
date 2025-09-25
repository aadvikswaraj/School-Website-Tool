import json

def json_frm(request, required_flds:list=None, optional_flds:list=None):
    '''
    It parses json form
    '''
    resp = {'correct':False}
    requestobj = None
    required_count = 0
    flds = {}
    try:
        requestobj = json.loads(request.body)
    except: pass
    
    if required_flds == None:
        required_flds = []
    
    if optional_flds == None:
        optional_flds = []

    if type(requestobj) == dict:        
        for key, val in requestobj.items():
            is_req_fld = key in required_flds
            is_opt_fld = key in optional_flds
            if is_req_fld or is_opt_fld:
                if val == None:
                    flds[key] = ''
                else:
                    flds[key] = val
                
                if is_req_fld:
                    required_count += 1
        
        flds_keys = flds.keys()
        for optional_fld in optional_flds:
            if optional_fld not in flds_keys:
                flds[optional_fld] = ''
    
        if len(required_flds) == required_count:
            resp['correct'] = True
            resp['flds'] = flds
    return resp