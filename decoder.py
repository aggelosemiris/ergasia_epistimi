def decode(instruction):

    # Έλεγχος εγκυρότητας εντολής
    instruction = instruction.upper()

    if len(instruction) != 4:
        raise ValueError("Η εντολή πρέπει να έχει 4 ψηφία")

    for digit in instruction:
        if digit not in "0123456789ABCDEF":
            raise ValueError("Μη έγκυρη δεκαεξαδική εντολή")

    opcode = instruction[0]

    # LOAD, STORE και JUMP
    if opcode in ["1", "2", "3", "B"]:
        operands = [instruction[1], instruction[2:4]]

    # MOVE
    elif opcode == "4":
        if instruction[1] != "0":
            raise ValueError("Μη έγκυρη εντολή MOVE")

        operands = [instruction[2], instruction[3]]

    # ADD και SUB
    elif opcode in ["5", "6"]:
        operands = [instruction[1], instruction[2], instruction[3]]

    # HALT
    elif opcode == "C":
        if instruction != "C000":
            raise ValueError("Μη έγκυρη εντολή HALT")

        operands = []

    else:
        raise ValueError("Άγνωστος κωδικός πράξης")

    return opcode, operands


def execute(opcode, operands, registers, ram, pc):

    halted = False

    # 1: Φόρτωση από τη RAM
    if opcode == "1":
        r = int(operands[0], 16)
        address = operands[1]

        registers[r] = ram.get(address, "00")

    # 2: Φόρτωση άμεσης τιμής
    elif opcode == "2":
        r = int(operands[0], 16)

        registers[r] = operands[1]

    # 3: Αποθήκευση στη RAM
    elif opcode == "3":
        r = int(operands[0], 16)
        address = operands[1]

        ram[address] = registers[r]

    # 4: Αντιγραφή καταχωρητή
    elif opcode == "4":
        r = int(operands[0], 16)
        s = int(operands[1], 16)

        registers[s] = registers[r]

    # 5: Πρόσθεση
    elif opcode == "5":
        r = int(operands[0], 16)
        s = int(operands[1], 16)
        t = int(operands[2], 16)

        result = int(registers[s], 16) + int(registers[t], 16)

        registers[r] = format(result % 256, "02X")

    # 6: Αφαίρεση
    elif opcode == "6":
        r = int(operands[0], 16)
        s = int(operands[1], 16)
        t = int(operands[2], 16)

        result = int(registers[s], 16) - int(registers[t], 16)

        registers[r] = format(result % 256, "02X")

    # B: Άλμα υπό συνθήκη
    elif opcode == "B":
        r = int(operands[0], 16)

        if registers[r] == "00":
            pc = int(operands[1], 16)

    # C: Τερματισμός
    elif opcode == "C":
        halted = True

    else:
        raise ValueError("Άγνωστος κωδικός πράξης")

    # Ο R0 παραμένει πάντα μηδέν
    registers[0] = "00"

    return pc, halted



def execute(opcode, operands, registers, ram, pc):

    halted = False  # Ο επεξεργαστής συνεχίζει να λειτουργεί

    # Opcode 1 — LOAD Direct
    if opcode == "1":

        r = int(operands[0], 16)  # Καταχωρητής προορισμού
        address = operands[1]    # Διεύθυνση της RAM

        registers[r] = ram.get(address, "00")

    # Opcode 2 — LOAD Immediate
    elif opcode == "2":

        r = int(operands[0], 16)  # Καταχωρητής προορισμού

        registers[r] = operands[1]  # Αποθήκευση άμεσης τιμής

    # Opcode 3 — STORE
    elif opcode == "3":

        r = int(operands[0], 16)  # Καταχωρητής πηγής
        address = operands[1]    # Διεύθυνση της RAM

        ram[address] = registers[r]  # Αποθήκευση στη RAM

    # Opcode 4 — MOVE
    elif opcode == "4":

        r = int(operands[0], 16)  # Καταχωρητής πηγής
        s = int(operands[1], 16)  # Καταχωρητής προορισμού

        registers[s] = registers[r]  # Αντιγραφή τιμής

    # Opcode 5 — ADD
    elif opcode == "5":

        r = int(operands[0], 16)  # Καταχωρητής αποτελέσματος
        s = int(operands[1], 16)  # Πρώτος καταχωρητής
        t = int(operands[2], 16)  # Δεύτερος καταχωρητής

        result = int(registers[s], 16) + int(registers[t], 16)

        registers[r] = format(result % 256, "02X")

    # Opcode 6 — SUB
    elif opcode == "6":

        r = int(operands[0], 16)  # Καταχωρητής αποτελέσματος
        s = int(operands[1], 16)  # Πρώτος καταχωρητής
        t = int(operands[2], 16)  # Δεύτερος καταχωρητής

        result = int(registers[s], 16) - int(registers[t], 16)

        registers[r] = format(result % 256, "02X")

    # Opcode B — CONDITIONAL JUMP
    elif opcode == "B":

        r = int(operands[0], 16)  # Καταχωρητής προς έλεγχο

        if registers[r] == "00":
            pc = int(operands[1], 16)  # Αλλαγή επόμενης εντολής

    # Opcode C — HALT
    elif opcode == "C":

        halted = True  # Τερματισμός επεξεργαστή

    # Μη αναγνωρίσιμο Opcode
    else:

        raise ValueError("Άγνωστος κωδικός πράξης")

    # Ο R0 πρέπει να παραμένει πάντα μηδέν
    registers[0] = "00"

    # Επιστροφή του PC και της κατάστασης τερματισμού
    return pc, halted