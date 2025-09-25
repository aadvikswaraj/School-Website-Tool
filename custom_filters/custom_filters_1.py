from django.utils import timezone
import unicodedata
import re
import pytz

def remove_extraspaces(string):
    """
    This Function Removes Extra Spaces like "  aadvik  \n    \n  swaraj   " to "aadvik swaraj"
    """
    return " ".join(string.split())

def remove_newlines_and_extra_spaces(string):
    return remove_extraspaces(string)

def set_as_js_variable(value):
    """
    This Function Replaces " form \" and ' from \'
    """
    if value != None and value != "":
        value = str(value)
        return str(value).replace("'","\\'").replace('"','\\"')
    else:
        return ""

def cap_first_letter(string):
    """
    This Function Capitalize only first character
    """
    if string != None:
        string = str(string)
        new_string = ""
        string_list = string.split(" ")
        for word in string_list:
            chars = word.split()
            chars[0] = chars[0].capitalize()
            string_list[string_list.index(word)] = "".join(chars)
        return  " ".join(string_list)
    else:
        return None

def strip_accents(text):

    try:
        text = unicode(text, 'utf-8')
    except NameError: 
        pass

    text = unicodedata.normalize('NFD', text).encode('ascii', 'ignore').decode("utf-8")

    return str(text)

def remove_special_chars(text):
    """
    This Function Removes Special Chars
    """
    return re.sub(r'\W+', '', strip_accents(str(text)))

def convert_to_localtime(utctime, format=None):
    if format == None:
        format = '%d-%m-%Y %H:%M'
    utc = utctime.replace(tzinfo=pytz.UTC)
    localtz = utc.astimezone(timezone.get_current_timezone())
    try:
        return localtz.strftime(format)
    except:
        return convert_to_localtime(utctime)