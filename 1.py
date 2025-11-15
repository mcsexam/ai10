import itertools

def solve_cryptarithmetic():
    letters = ('T', 'W', 'O', 'F', 'U', 'R')

    for perm in itertools.permutations(range(10), len(letters)):
        mapping = dict(zip(letters, perm))

        # Leading letters cannot be zero
        if mapping['T'] == 0 or mapping['F'] == 0:
            continue

        TWO = mapping['T'] * 100 + mapping['W'] * 10 + mapping['O']
        FOUR = mapping['F'] * 1000 + mapping['O'] * 100 + mapping['U'] * 10 + mapping['R']

        if TWO + TWO == FOUR:
            print("Solution found:")
            print(f"T = {mapping['T']}")
            print(f"W = {mapping['W']}")
            print(f"O = {mapping['O']}")
            print(f"F = {mapping['F']}")
            print(f"U = {mapping['U']}")
            print(f"R = {mapping['R']}")
            print(f"Result: {TWO} + {TWO} = {FOUR}")
            return True

    print("No solution found.")
    return False


if __name__ == "__main__":
    solve_cryptarithmetic()
