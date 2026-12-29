from django import template

register = template.Library()

@register.filter
def truncate_words(value, count):
    words = value.split()
    return ' '.join(words[:count])