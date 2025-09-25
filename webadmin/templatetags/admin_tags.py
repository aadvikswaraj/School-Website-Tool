from django import template

register = template.Library()

@register.filter(name='loggedin_name')
def loggedin_name(name):
    return name.split(' ')[0]