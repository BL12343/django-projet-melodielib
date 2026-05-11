from django import template

from music.models import format_duration

register = template.Library()


@register.filter
def duration_short(value):
    if not value:
        return "0:00"
    return format_duration(value)


@register.filter
def is_selected(value, selected_ids):
    return str(value) in selected_ids
