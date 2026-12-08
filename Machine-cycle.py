# Η RAM συνδέει κάθε διεύθυνση με το byte που βρίσκεται εκεί.
ram = {}

# Οι καταχωρητές συνδέουν κάθε όνομα, όπως "R3", με την τιμή του.
registers = {}

# Ο PC κρατά τη διεύθυνση της επόμενης εντολής.
pc = 0

# Ο IR κρατά την εντολή που φέραμε από τη RAM.
ir = "0000"


def reset_cpu():
    # Θα δώσουμε νέες τιμές στον PC και στον IR που ορίσαμε πιο πάνω.
    global pc, ir

    # Αδειάζουμε τη μνήμη και σβήνουμε τις προηγούμενες τιμές των καταχωρητών.
    ram.clear()
    registers.clear()

    # Φτιάχνουμε τους 16 καταχωρητές, από R0 έως RF, με αρχική τιμή "00".
    for number in range(16):
        register_name = f"R{number:X}"
        registers[register_name] = "00"

    # Η επόμενη ανάγνωση θα αρχίσει από τη θέση 00 της RAM.
    pc = 0

    # Η μηχανή ξεκινά χωρίς να έχει φέρει ακόμη κάποια εντολή.
    ir = "0000"


def load_program(program_bytes, start_address=0):
    # Η RAM έχει 256 θέσεις, από 0 έως 255.
    if start_address < 0 or start_address > 255:
        print("Η διεύθυνση έναρξης πρέπει να είναι από 00 έως FF.")
        return

    # Ελέγχουμε ότι χωράνε όλα τα bytes από τη θέση έναρξης.
    if start_address + len(program_bytes) > 256:
        print("Το πρόγραμμα δεν χωράει στη RAM.")
        return

    # Ελέγχουμε όλα τα bytes πριν γράψουμε στη RAM.
    hex_digits = "0123456789ABCDEF"

    for byte in program_bytes:
        # Κάθε byte γράφεται ως κείμενο δύο χαρακτήρων.
        if len(byte) != 2:
            print("Κάθε byte πρέπει να έχει δύο δεκαεξαδικά ψηφία.")
            return

        # Κάνουμε τα γράμματα κεφαλαία και ελέγχουμε ένα ψηφίο τη φορά.
        for digit in byte.upper():
            position = hex_digits.find(digit)

            # Η find επιστρέφει -1 όταν δεν βρίσκει το ψηφίο.
            if position == -1:
                print("Το byte περιέχει μη έγκυρο δεκαεξαδικό ψηφίο.")
                return

    # Αφού περάσουν όλοι οι έλεγχοι, γράφουμε τα bytes στη RAM.
    for index in range(len(program_bytes)):
        address = start_address + index
        address_key = f"{address:02X}"
        ram[address_key] = program_bytes[index].upper()


def fetch():
    # Θα ενημερώσουμε τον PC και τον IR που ορίσαμε έξω από τη συνάρτηση.
    global pc, ir

    # Υπολογίζουμε τις δύο διευθύνσεις από τις οποίες θα διαβάσουμε.
    first_address = f"{pc:02X}"
    second_address = f"{(pc + 1) % 256:02X}"

    # Διαβάζουμε ένα byte από κάθε διεύθυνση.
    # Αν η θέση είναι άγραφη, παίρνουμε "00".
    first_byte = ram.get(first_address, "00")
    second_byte = ram.get(second_address, "00")

    # Ενώνουμε τα δύο bytes για να φτιάξουμε την εντολή.
    ir = first_byte + second_byte

    # Ο PC δείχνει πλέον από πού θα ξεκινήσει η επόμενη ανάγνωση.
    pc = (pc + 2) % 256

    # Δίνουμε την εντολή πίσω στον κώδικα που κάλεσε τη fetch.
    return ir