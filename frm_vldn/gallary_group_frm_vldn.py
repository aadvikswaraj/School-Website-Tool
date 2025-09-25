from frm_vldn.basic_frm_vldn import validate_string_length
from bdps.settings import gallary_types

def validate_title(title):
    '''
    This Function Validates Title
    '''
    return validate_string_length(title, max_length=100, min_length=1)

def validate_only_for(only_for):
    '''
    This Function Validates Content
    '''
    if only_for == None:
        return 'null'
    elif type(only_for) != list or len(only_for) == 0:
        return 'error'
    else:
        for i in only_for:
            if i not in gallary_types:
                return 'error'
        return 'success'