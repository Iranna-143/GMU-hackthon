DISEASE_LABELS = {
    "example_class": {
        "en": "Example Disease",
        "kn": None
    }
}


def get_disease_label(class_name, language="en"):

    if language not in ("en", "kn"):
        raise ValueError(
            "Unsupported language. Use 'en' or 'kn'."
        )

    if class_name not in DISEASE_LABELS:
        raise ValueError(
            f"Unknown disease class: {class_name}"
        )

    labels = DISEASE_LABELS[class_name]

    if language == "kn":
        return labels.get("kn") or labels["en"]

    return labels["en"]