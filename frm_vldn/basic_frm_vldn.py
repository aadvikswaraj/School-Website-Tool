import re

def validate_id(id):
    """
    This Funtion Validates the Id
    """
    try:
        if id == None:
            return "null"
        else:
            id = str(id)
        if count_chars(id) == 0 or len(id) == 0:
            return "null"
        elif id.isnumeric() or float(id) != 0:
            return "success"
        else:
            return "error"
    except:
        return "error"

def is_number(string):
    if string == None:
        return False
    if type(string) != str:
        string == ''
    try:
        float(string)
        return True
    except:
        return False

def is_float(string):
    return is_number(string)

def validate_string_length(string,max_length:int,min_length:int=1,check_only_num:bool=False):
    """
    This Funtion Validates String Length
    """ 
    try:
        if string == None:
            return "null"
        else:
            string = str(string)
        if count_chars(string) == 0:
            if min_length == 0 or max_length == 0:
                return "success"
            else:
                return "null"
        elif len(string) <= max_length and len(string) >= min_length:
            if check_only_num == True and is_float(string) == True:
                return "error"
            else:
                return "success"
        else:
            return "error"
    except:
        return "error"

def validate_email_basic(email):
    """
    This function validates the Email in True with email or False
    """
    email_pattern = r"(^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$)"
    test_result = re.search(email_pattern, email)
    return_result = False
    if test_result == None:
        return_result = False
    else:
        return_result = True
    return return_result

def validate_india_phone(mobile_number):
    """
    This Function Validates the India Mobile Number in True or False
    """
    mobile_number = str(mobile_number)
    def check_starting_digit(mobile_number):
        starting_digits_of_mobile_number = ["1","6","7","8","9"]
        result = False
        for starting_digit in starting_digits_of_mobile_number:
            if starting_digit == mobile_number[0]:
                result = True
                break
        return result
    if mobile_number.isnumeric() and len(mobile_number) == 10 and check_starting_digit(mobile_number):
        return True
    else:
        return False

def count_chars(string):
    """
    This Functions returns no. of chars exclude spaces
    """
    try:
        string = str(string)
        no_of_chars = 0
        if string == None or len(string) == 0:
            return 0
        else:
            for char in string:
                if char.isspace() != True:
                    no_of_chars += 1
            return no_of_chars
    except:
        return 0

def xount_chars_string(string):
    return count_chars(string)
    
def check_spaces(string):
    if type(string) == None:
        string = ''
    if type(string) != str:
        string = str(string)
    for char in string:
        if char.isspace() == True:
            return True
    return False

allowed_image_formats = ('jpg', 'jpeg', 'gif', 'png', 'bmp', 'tif', 'tiff', 'jfif')
allowed_video_formats = ('mov', 'mp4', 'webm', 'ogg')

def validate_image(image):
    '''
    This Function Validates Image
    '''
    resp = 'error'
    if image == None:
        resp = 'null'
    try:
        format = image.name.split('.').pop().lower()
        if format in allowed_image_formats:
            resp = 'success'
        else:
            resp = 'error'
    except:
        resp = 'error'
    return resp

def validate_file(file):
    '''
    This Function Validates File
    '''
    resp = {'status':'error'}
    if file == None:
        resp['status'] = 'null'
    try:
        format = file.name.split('.').pop().lower()
        if format in [*allowed_image_formats, *allowed_video_formats]:
            resp['status'] = 'success'
            if format in allowed_image_formats:
                resp['type'] = 'image'
            elif format in allowed_video_formats:
                resp['type'] = 'video'
        else:
            resp['status'] = 'error'
    except:
        resp['status'] = 'error'
    return resp

def check_item_exists_in_list(item, items_list:list):
    """
    This Funtion Item exists in List
    """
    if item == None:
        return "null"
    else:
        item = str(item)
    if count_chars(item) == 0:
        return "null"
    elif item in items_list:
        return "success"
    else:
        return "error"

def validate_boolean(val):
    if val == None:
        return "null"
    elif type(val) == bool:
        return "success"
    else:
        return "error"

def validate_number(num, min:int=1, max:int=9999999999):
    '''
    This Funtion Validates Number
    '''
    if num == None:
        return 'null'
    else:
        num = str(num)
    if count_chars(num) == 0:
        if min == 0 or max == 0:
            return 'success'
        else:
            return 'null'
    elif num.isnumeric() and float(num) >= min and float(num) <= max:
        return 'success'
    else:
        return 'error'


def validate_float(num, min:int=1, max:int=9999999999, upto_decimal_places:int=1):
    '''
    This Funtion Validates Price
    '''
    if num == None:
        return 'null'
    else:
        num = str(num)
    if count_chars(num) == 0:
        return 'null'
    elif is_float(num) == True and float(num) > 0 and num.endswith('.') == False and num.count('.') <= 1 and float(num) >= min and float(num) <= max and ((num.count('.') == 1 and len(num.split('.')[1]) > 0 and len(num.split('.')[1]) <= upto_decimal_places) or (num.count('.') == 0)):
        return 'success'
    else:
        return 'error'