from validators import verhoeff_validate

test_cases = [
    ("236", True),
    ("12345", False),
    ("123451", True),
    ("142857", False),
    ("1428570", True),
]

for number, expected in test_cases:
    result = verhoeff_validate(number)

    print(
        number,
        "PASS" if result == expected else "FAIL",
        "Expected:", expected,
        "Got:", result
    )


# from validators import verhoeff_validate

# test_cases = [
#     ("236", True),
#     ("12345", False),
#     ("123451", True),
#     ("142857", True),
#     ("1428570", True),
# ]

# for number, expected in test_cases:
#     result = verhoeff_validate(number)

#     print(
#         number,
#         "PASS" if result == expected else "FAIL",
#         "Expected:", expected,
#         "Got:", result
#     )