from blp_logic import BLPModel


def print_state(blp):
    print("\n--- Current BLP State ---")

    for name in sorted(blp.subjects.keys()):
        data = blp.subjects[name]
        print(f"[Subject] {name}: Curr={data['current_level']}, Max={data['max_level']}")

    object_order = ["pub.txt", "emails.txt", "username.txt", "password.txt"]

    for name in object_order:
        data = blp.objects[name]
        print(f"[Object] {name}: Lvl={data['level']}")

    print("-" * 30)


def init_system():
    blp = BLPModel()

    blp.add_subject("alice", "U", "S")
    blp.add_subject("bob", "C", "C")
    blp.add_subject("eve", "U", "U")

    blp.add_object("pub.txt", "U")
    blp.add_object("emails.txt", "C")
    blp.add_object("username.txt", "S")
    blp.add_object("password.txt", "TS")

    return blp


def do_read(blp, subject, obj):
    print(f"> Action: {subject} READ {obj}...")
    allowed, msg, info = blp.read(subject, obj)
    print(f"> {msg}")
    if info:
        print(f"> {info}")
    print_state(blp)


def do_write(blp, subject, obj):
    print(f"> Action: {subject} WRITE {obj}...")
    allowed, msg = blp.write(subject, obj)
    print(f"> {msg}")
    print_state(blp)


def do_set_level(blp, subject, level):
    print(f"> Action: {subject} SET_LEVEL {level}...")
    success, msg = blp.set_level(subject, level)
    print(f"> {msg}")
    print_state(blp)


def run_case(case_num):
    blp = init_system()

    print(f"\n{'=' * 20} CASE #{case_num} {'=' * 20}\n")
    print("[System] Initializing Default State...")

    if case_num == 1:
        do_read(blp, "alice", "emails.txt")

    elif case_num == 2:
        do_read(blp, "alice", "password.txt")

    elif case_num == 3:
        do_read(blp, "eve", "pub.txt")

    elif case_num == 4:
        do_read(blp, "eve", "emails.txt")

    elif case_num == 5:
        do_read(blp, "bob", "password.txt")

    elif case_num == 6:
        do_read(blp, "alice", "emails.txt")
        do_write(blp, "alice", "pub.txt")

    elif case_num == 7:
        do_read(blp, "alice", "emails.txt")
        do_write(blp, "alice", "password.txt")

    elif case_num == 8:
        do_read(blp, "alice", "emails.txt")
        do_write(blp, "alice", "emails.txt")
        do_read(blp, "alice", "username.txt")
        do_write(blp, "alice", "emails.txt")

    elif case_num == 9:
        do_read(blp, "alice", "username.txt")
        do_write(blp, "alice", "emails.txt")
        do_read(blp, "alice", "password.txt")
        do_write(blp, "alice", "password.txt")

    elif case_num == 10:
        do_read(blp, "alice", "pub.txt")
        do_write(blp, "alice", "emails.txt")
        do_read(blp, "bob", "emails.txt")

    elif case_num == 11:
        do_read(blp, "alice", "pub.txt")
        do_write(blp, "alice", "username.txt")
        do_read(blp, "bob", "username.txt")

    elif case_num == 12:
        do_read(blp, "alice", "pub.txt")
        do_write(blp, "alice", "password.txt")
        do_read(blp, "bob", "password.txt")

    elif case_num == 13:
        do_read(blp, "alice", "pub.txt")
        do_write(blp, "alice", "emails.txt")
        do_read(blp, "eve", "emails.txt")

    elif case_num == 14:
        do_read(blp, "alice", "emails.txt")
        do_write(blp, "alice", "pub.txt")
        do_read(blp, "eve", "pub.txt")

    elif case_num == 15:
        do_set_level(blp, "alice", "S")
        do_read(blp, "alice", "username.txt")

    elif case_num == 16:
        do_read(blp, "alice", "emails.txt")
        do_set_level(blp, "alice", "U")
        do_write(blp, "alice", "pub.txt")
        do_read(blp, "eve", "pub.txt")

    elif case_num == 17:
        do_read(blp, "alice", "username.txt")
        do_set_level(blp, "alice", "C")
        do_write(blp, "alice", "emails.txt")
        do_read(blp, "eve", "emails.txt")

    elif case_num == 18:
        do_read(blp, "eve", "pub.txt")
        do_read(blp, "eve", "emails.txt")

    else:
        print("Invalid case number.")


def main():
    print("=" * 60)
    print("Bell-LaPadula (BLP) Simulator CLI")
    print("=" * 60)

    while True:
        print("\nOptions:")
        print("[1-18] Run a specific test case (1 to 18)")
        print("[A] Run all test cases sequentially")
        print("[Q] Quit")

        choice = input("\nEnter choice: ").strip().upper()

        if choice == 'Q':
            print("Exiting...")
            break

        elif choice == 'A':
            for i in range(1, 19):
                run_case(i)
                if i != 18:
                    input("\nPress Enter to continue to next case...")

        elif choice.isdigit() and 1 <= int(choice) <= 18:
            run_case(int(choice))

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()