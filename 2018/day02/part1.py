with open("./input.txt", "r") as file:
    Data = file.read().strip()


def findChecksum(Data, k):

    # Dividing sent message in packets of k bits.
    c1 = Data[0:k]
    c2 = Data[k : 2 * k]
    c3 = Data[2 * k : 3 * k]
    c4 = Data[3 * k : 4 * k]

    # Calculating the binary sum of packets
    Sum = bin(int(c1, 2) + int(c2, 2) + int(c3, 2) + int(c4, 2))[2:]

    # Adding the overflow bits
    if len(Sum) > k:
        x = len(Sum) - k
        Sum = bin(int(Sum[0:x], 2) + int(Sum[x:], 2))[2:]
    if len(Sum) < k:
        Sum = "0" * (k - len(Sum)) + Sum

    # Calculating the complement of sum
    Checksum = ""
    for i in Sum:
        if i == "1":
            Checksum += "0"
        else:
            Checksum += "1"
        print(Checksum)
