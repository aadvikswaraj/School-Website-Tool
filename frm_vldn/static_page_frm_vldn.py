from frm_vldn.basic_frm_vldn import validate_string_length

def validate_title(title):
    '''
    This Function Validates Title
    '''
    return validate_string_length(title, max_length=100, min_length=1)

def validate_slug(slug):
    '''
    This Function Validates Slug
    '''
    vr = validate_string_length(slug, max_length=100, min_length=1)
    if vr == 'success':
        if not str(slug).isspace():
            return vr
        else:
            return 'error'
    else:
        return vr

def validate_content(content):
    '''
    This Function Validates Content
    '''
    try: 
        return validate_string_length(content, max_length=len(content), min_length=1)
    except:
        return 'error'