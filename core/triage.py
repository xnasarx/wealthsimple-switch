def assign_path(account_type, gain, bank_recent):

    reasoning = ""

    if account_type in ["TFSA", "RRSP"] and bank_recent == "No":
        reasoning = "Registered account without recent advisor involvement."
        return "green", reasoning

    if account_type == "Non-Registered" and gain == "Yes":
        reasoning = "Capital gains risk."
        return "human", reasoning

    if bank_recent == "Yes":
        reasoning = "Possible deferred sales charges."
        return "human", reasoning

    return "human", "Ambiguous case."