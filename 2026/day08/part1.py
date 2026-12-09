def generate_password():
    seed = "mjncshkq"
    password_start = 1405
    password_length = 16

    required_length = password_start + password_length
    the_string = seed
    step = 1

    while len(the_string) < required_length:
        start = step - 1
        copied = the_string[start : start + step][::-1]
        the_string += copied
        step += 1
        # print(copied)

    return the_string[password_start - 1 : password_start - 1 + password_length]


print(generate_password())
