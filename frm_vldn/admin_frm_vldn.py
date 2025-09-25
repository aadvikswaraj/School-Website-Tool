from frm_vldn.basic_frm_vldn import check_item_exists_in_list, validate_email_basic,validate_india_phone, validate_string_length, count_chars
from bdps.json_utils_path import indian_states_path
import json

def validate_name(name):
    '''
    This Function Validates Name
    '''
    return validate_string_length(name,max_length=50, min_length=1)

def validate_username(name):
    '''
    This Function Validates Name
    '''
    return validate_string_length(name,max_length=50, min_length=1)

def validate_password(password):
    '''
    This Function Validates Password
    '''
    return validate_string_length(password,max_length=20, min_length=6)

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

def validate_city(city):
    '''
    This Function Validates City Name
    '''
    return validate_string_length(city, 100, 1)

def validate_state(state):
    '''
    This Function Validates State
    '''
    with open(indian_states_path) as fp:
        states = json.load(fp)
    return check_item_exists_in_list(state, states)