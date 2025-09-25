from telnetlib import EC
from frm_vldn.basic_frm_vldn import count_chars, validate_email_basic, validate_india_phone, validate_string_length

def validate_name(name):
    '''
    This Function Validates Name
    '''
    return validate_string_length(name, max_length=50, min_length=1)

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

def validate_message(msg):
    '''
    This Function Validates Message
    '''
    return validate_string_length(string=msg, max_length=4000, min_length=1)