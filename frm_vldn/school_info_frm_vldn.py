from frm_vldn.basic_frm_vldn import count_chars, validate_email_basic, validate_india_phone, validate_string_length

def validate_timing(timing):
    '''
    This Function Validates School Timing
    '''
    return validate_string_length(timing, max_length=100, min_length=1)

def validate_phone(phone):
    '''
    This Function Validates Phone
    '''
    if phone == None:
        return 'null'
    else:
        phone = str(phone)
    if count_chars(phone) == 0:
        return 'null'
    elif validate_india_phone(phone):
        return 'success'
    else:
        return 'error'

def validate_email(email):
    '''
    This Function Validates Email
    '''
    if email == None:
        return 'null'
    else:
        email = str(email) 
    if count_chars(email) == 0:
        return 'null'
    elif len(email) <= 320 and validate_email_basic(email):
        return 'success'
    else:
        return 'error'

def validate_fax(fax):
    '''
    This Function Validates Phone
    '''
    if fax == None:
        return 'null'
    else:
        fax = str(fax)
    if count_chars(fax) == 0:
        return 'null'
    elif validate_india_phone(fax):
        return 'success'
    else:
        return 'error'

def validate_url(url):
    '''
    This Function Validates Slug
    '''
    return validate_string_length(url, max_length=500, min_length=1)