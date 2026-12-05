import random

def generate_random_promt():
    promt_data = {
        "style": ["Hentai,"
                  ],
        "sex": [
            "girl, "
        ],
        "cloth": [
            "naked, "
        ],
        "person": [
            "furry cat, ",
            "furry dog, ",
            "furry dragon, ",
        ],
        "sex_type": [
            "furry vagina, sex",
            "blowjob furry penis, sex",
            "show furry vagina, sex",
            "furry number1 lick vagina furry number 2, sex"
        ]
    }
    return random.choice(promt_data["style"]),random.choice(promt_data["sex"]),random.choice(promt_data["cloth"]),random.choice(promt_data["sex_type"]),random.choice(promt_data["person"])
