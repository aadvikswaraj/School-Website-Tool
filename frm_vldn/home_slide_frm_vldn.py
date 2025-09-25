from frm_vldn.basic_frm_vldn import validate_string_length

def validate_title(title):
    '''
    This Function Validates Title
    '''
    return validate_string_length(title, max_length=100, min_length=1)

def validate_url(url):
    '''
    This Function Validates Slug
    '''
    return validate_string_length(url, max_length=500, min_length=1)