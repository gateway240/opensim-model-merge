def rename_mesh(name: str) -> str:
    # Replace all occurrences of '_r_' with '_l_'
    name = name.replace("_r_", "_l_")

    # Replace 'r_' at the start with 'l_'
    if name.startswith("r_"):
        name = "l_" + name[2:]

    # Replace '_r' at the end with '_l'
    if name.endswith("_r"):
        name = name[:-2] + "_l"

    # Replace single 'r' at the start ONLY if the whole string is 'r' or followed by underscore
    if name.startswith("r") and (len(name) == 1 or name[1] == "_"):
        name = "l" + name[1:]

    # Replace single 'r' at the end ONLY if preceded by underscore or is the whole string
    if name.endswith("r") and (len(name) == 1 or name[-2] == "_"):
        name = name[:-1] + "l"

    return name


def rename_mesh_file(name: str) -> str:
    if name.startswith("r"):
        return "l" + name[1:]
    return name


def remove_negatives_from_string(s: str) -> str:
    """
    Takes a string of space-separated numbers and returns a string
    with all negative signs removed (i.e., absolute values).
    """
    try:
        # Split the string, convert to float, take absolute value
        numbers = [abs(float(num)) for num in s.split()]
        # Convert back to string with full precision
        return " ".join(repr(num) for num in numbers)
    except ValueError:
        raise ValueError(
            "Input string must contain only valid float numbers separated by spaces."
        )


def all_negatives_from_string(s: str) -> str:
    """
    Takes a string of space-separated numbers and returns a string
    with all negative signs added.
    """
    try:
        # Split the string, convert to float, take absolute value
        numbers = [-abs(float(num)) for num in s.split()]
        # Convert back to string with full precision
        return " ".join(repr(num) for num in numbers)
    except ValueError:
        raise ValueError(
            "Input string must contain only valid float numbers separated by spaces."
        )


def flip_signs_in_string(s: str) -> str:
    """
    Takes a string of space-separated numbers and returns a string
    with all signs flipped (positive becomes negative and vice versa).
    """
    try:
        numbers = [-float(num) for num in s.split()]
        return " ".join(repr(num) for num in numbers)
    except ValueError:
        raise ValueError(
            "Input string must contain only valid float numbers separated by spaces."
        )


def apply_signs(signs_str: str, numbers_str: str) -> str:
    """
    Apply a sequence of '+' or '-' signs to numbers in a string.

    Parameters:
      signs_str (str): Space-separated signs, e.g. '- - +'
      numbers_str (str): Space-separated numbers, e.g. '0.0014 -0.0152 0.0028'

    Returns:
      str: space-separated numbers with signs applied
    """
    signs = signs_str.split()
    numbers = numbers_str.split()

    if len(signs) != len(numbers):
        raise ValueError("Number of signs and numbers must be equal")

    result = []
    for sign, num_str in zip(signs, numbers):
        num = abs(float(num_str))
        if sign == "-":
            num = -num
        elif sign != "+":
            raise ValueError(f"Invalid sign: {sign}")
        result.append(repr(num))

    return " ".join(result)


def flip_first_number_sign(s: str) -> str:
    """
    Given a space-separated string of numbers, flips the sign of the first number only.

    Parameters:
        s (str): Input string, e.g. '0.0983 0.0167 0.0042'

    Returns:
        str: Modified string with the first number's sign flipped.
    """
    numbers = s.split()
    if not numbers:
        return s  # return original string if empty

    # Flip the sign of the first number
    first_flipped = -float(numbers[0])

    # Keep the rest as-is
    result = [repr(first_flipped)] + numbers[1:]

    return " ".join(result)
