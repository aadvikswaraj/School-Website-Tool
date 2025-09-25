from frm_vldn.basic_frm_vldn import count_chars, validate_email_basic, validate_india_phone, validate_string_length, check_item_exists_in_list

def validate_student_name(student_name):
    '''
    This Function Validates Student Name
    '''
    return validate_string_length(student_name, max_length=100, min_length=1)

def validate_grade(grade):
    '''
    This Function Validates Grade
    '''
    grades = ['lkg' ,'ukg', 'nursury', '1', '2', '3', '4', '5', '6', '8', '9', '10', '11', '12']
    return check_item_exists_in_list(item=grade, items_list=grades)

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