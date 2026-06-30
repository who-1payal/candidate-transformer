import phonenumbers


def normalize_phones(phones, region="IN"):
    """
    Normalize phone numbers to E.164 format.
    """

    normalized = []

    for phone in phones:
        try:
            number = phonenumbers.parse(phone, region)

            if phonenumbers.is_valid_number(number):
                normalized.append(
                    phonenumbers.format_number(
                        number,
                        phonenumbers.PhoneNumberFormat.E164
                    )
                )

        except:
            pass

    return list(set(normalized))