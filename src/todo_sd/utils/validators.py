def validate_length(field_name, value, max_length):
    """
    Validates that the value's length does not exceed max_length.
    Raises ValueError if the limit is exceeded.
    """
    if len(value) > max_length:
        raise ValueError(f"{field_name} cannot exceed {max_length} characters.")
