def validate_candidate(candidate):
    """
    Validate the projected candidate output.
    Raises an exception if validation fails.
    """

    required_fields = [
        "full_name",
        "primary_email",
        "primary_phone"
    ]

    # Check required fields
    for field in required_fields:
        if field not in candidate:
            raise ValueError(f"Missing required field: {field}")

        if candidate[field] is None:
            raise ValueError(f"{field} cannot be None")

    # Type validation
    if not isinstance(candidate["full_name"], str):
        raise TypeError("full_name must be a string")

    if not isinstance(candidate["primary_email"], str):
        raise TypeError("primary_email must be a string")

    if not isinstance(candidate["primary_phone"], str):
        raise TypeError("primary_phone must be a string")

    # Skills are optional, but if present they must be a list
    if "skills" in candidate and not isinstance(candidate["skills"], list):
        raise TypeError("skills must be a list")

    # Confidence is optional, but if present it should be numeric
    if "overall_confidence" in candidate:
        if not isinstance(candidate["overall_confidence"], (int, float)):
            raise TypeError("overall_confidence must be a number")

    return True