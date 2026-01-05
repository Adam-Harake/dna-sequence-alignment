banner = r"""
============================================
    PROJECT HELIX: DNA ALIGNMENT
============================================
    🧬 Optimizing DNA Storage & Transmission   
    🚀 Accelerating Bioinformatics Research  

    A--T   C--G   G--C   T--A   A--T   G--C
    |      |      |      |      |      |
    T--A   G--C   C--G   A--T   T--A   C--G
============================================
"""

menu = '''\nPlease choose one of the options below:
\tA. DNA Sequence Alignment
\tH. Display the menu of options.
\tX. Exit.'''

action = '''\n:~What do you want to do:
    a (add indel)
    d (delete indel)
    s (score)
    q (quit) ~:'''


dna_letters = "ATCGatcg"

"\n:~Enter option ~:"

"\n:~Input String 1 ~:"

":~Input String 2 ~:"

"Invalid characters in the DNA sequence\n"


"Insert index out of range\n"


"Insert index out of range\n"
":~Before what index ~:"

"\n:~Work on which string (1 or 2) ~:"



"Delete index out of range\n"
":~Delete what  ~:"
"Not an indel"





#f"\nMatches: {} Mismatches: {}"
#f"String 1: {}"
#f"String 2: {}"
"Invalid options. Please try again"


# Exit message when the user chooses to exit the program
"Exiting program...\nBeware of computational biologist they screw genes and protein!"
print(banner)
#print('Please choose one of the options below:')
print(menu)
while True:
    s = input('\n:~Enter option ~:')
    s = s.upper()
    if s == 'A':
        while True:
            sequence_one = input('\n:~Input String 1 ~:')
            length_one = len(sequence_one)
            index_sequence_one = length_one - 1
            i = 0
            wrong_count_one = 0
            while i <= index_sequence_one:
                if sequence_one[i] in dna_letters:
                    i += 1
                    continue
                else:
                    print("Invalid characters in the DNA sequence\n")
                    wrong_count_one += 1
                    break
            if wrong_count_one == 0:
                break
        while True:
            sequence_two = input(':~Input String 2 ~:')
            length_two = len(sequence_two)
            index_sequence_two = length_two - 1
            i_two = 0
            wrong_count_two = 0
            while i_two <= index_sequence_two:
                if sequence_two[i_two] in dna_letters:
                    i_two += 1
                    continue
                else:
                    print("Invalid characters in the DNA sequence\n")
                    wrong_count_two += 1
                    break
            if wrong_count_two == 0:
                break
        while True:
            answer_action = input(action)
            answer_action = answer_action.lower()
            if answer_action == 'a':
                string_choice = input("\n:~Work on which string (1 or 2) ~:")
                while True:
                    string_choice = int(string_choice)
                    index_choice = input(":~Before what index ~:")
                    index_choice = int(index_choice)
                    if string_choice == 1:
                        #check if index is out of range
                        if index_choice > index_sequence_one:
                            print('Insert index out of range\n')
                            continue
                        # Insert indel ('-') in sequence_one, align sequence_two
                        sequence_one = sequence_one[:index_choice] + '-' + sequence_one[index_choice:]
                        sequence_two = sequence_two[:index_choice] + sequence_two[index_choice:]  # Keep same length
                        break

                    elif string_choice == 2:
                        #check if index is out of range
                        if index_choice > index_sequence_two:
                            print('Insert index out of range\n')
                            continue
                        # Insert indel ('-') in sequence_two, align sequence_one
                        sequence_two = sequence_two[:index_choice] + '-' + sequence_two[index_choice:]
                        sequence_one = sequence_one[:index_choice] + sequence_one[index_choice:]  # Keep same length
                        break
            elif answer_action == 'd':
                while True:
                    string_choice = input("\n:~Work on which string (1 or 2) ~:")
                    string_choice = int(string_choice)

                    while True:
                        index_delete = input(":~Delete what  ~:")
                        index_delete = int(index_delete)
                        if string_choice == 1:
                            if index_delete > index_sequence_two:
                                print('Delete index out of range\n')
                                continue
                            if sequence_one[index_delete] == "-":
                                sub_first_one = sequence_one[:index_delete]
                                sub_second_one = sequence_two[index_delete + 1:]
                                sequence_one = sub_first_one + sub_second_one
                                break
                            else:
                                print("Not an indel")
                                break
                        elif string_choice == 2:
                            if index_delete > index_sequence_two:
                                print('Delete index out of range\n')
                                continue
                            if sequence_two[index_delete] == "-":
                                sub_first_two = sequence_two[:index_delete]
                                sub_second_two = sequence_two[index_delete + 1:]
                                sequence_two = sub_first_two + sub_second_two
                                break
                            else:
                                print("Not an indel")
                                break
                        break
                    break
            elif answer_action == 's':
                length_one = len(sequence_one)
                length_two = len(sequence_two)
                index_sequence_one = length_one - 1
                index_sequence_two = length_two - 1
                match = 0
                miss_match = 0

                sequence_one_lower = sequence_one.lower()
                sequence_two_lower = sequence_two.lower()

                sub_one = ""
                sub_two = ""

                # Case when first sequence is longer
                if index_sequence_one > index_sequence_two:
                    i = 0
                    while i <= index_sequence_two:
                        if sequence_one_lower[i] == sequence_two_lower[i]:
                            match += 1
                            sub_one += sequence_one[i].lower()
                            sub_two += sequence_two[i].lower()
                        else:
                            miss_match += 1
                            sub_one += sequence_one[i].upper()
                            sub_two += sequence_two[i].upper()
                        i += 1

                    # Add dashes for alignment
                    index_difference = index_sequence_one - index_sequence_two
                    sub_two += '-' * index_difference
                    sub_one += sequence_one[i:].capitalize()
                    miss_match += index_difference

                # Case when second sequence is longer
                elif index_sequence_one < index_sequence_two:
                    i = 0
                    while i <= index_sequence_one:
                        if sequence_one_lower[i] == sequence_two_lower[i]:
                            match += 1
                            sub_one += sequence_one[i].lower()
                            sub_two += sequence_two[i].lower()
                        else:
                            miss_match += 1
                            sub_one += sequence_one[i].upper()
                            sub_two += sequence_two[i].upper()
                        i += 1

                    # Add dashes for alignment
                    index_difference = index_sequence_two - index_sequence_one
                    sub_one += '-' * index_difference
                    sub_two += sequence_two[i:].capitalize()
                    miss_match += index_difference

                # Case when both sequences are equal length
                else:
                    i = 0
                    while i <= index_sequence_one:
                        if sequence_one_lower[i] == sequence_two_lower[i]:
                            match += 1
                            sub_one += sequence_one[i].lower()
                            sub_two += sequence_two[i].lower()
                        else:
                            miss_match += 1
                            sub_one += sequence_one[i].upper()
                            sub_two += sequence_two[i].upper()
                        i += 1

                # Print formatted output
                print('\nMatches:', match, 'Mismatches:', miss_match)
                print('String 1:', sub_one)
                print('String 2:', sub_two)
            elif answer_action == 'q':
                break
    elif s == "H":
        print(menu)
        continue
    elif s == "X":
        print('Exiting program...')
        print('Beware of computational biologist they screw genes and protein!')
        break
    else:
        print('Invalid options. Please try again')
        print(menu)
        continue