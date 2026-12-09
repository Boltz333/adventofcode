with open("input.txt", "r") as f:
    data = f.read().splitlines()
    print(data)


def rules():
    obstrucction = "#"
    damaged_trace = "."
    vertical_trace = "|"
    horizontal_trace = "-"
    below_and_right = "F"
    below_and_left = "7"
    above_and_right = "L"
    above_and_left = "J"


# def main():
#   rules()
#  for i in data:
