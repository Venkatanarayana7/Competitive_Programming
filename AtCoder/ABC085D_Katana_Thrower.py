import sys
import math

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    N = int(input_data[0])
    H = int(input_data[1])
    slashes = []
    throws = []
    idx = 2
    for _ in range(N):
        slashes.append(int(input_data[idx]))
        throws.append(int(input_data[idx+1]))
        idx += 2
    max_slash = max(slashes)
    good_throws = [b for b in throws if b > max_slash]
    good_throws.sort(reverse=True)
    attack_count = 0
    for throw_damage in good_throws:
        H -= throw_damage
        attack_count += 1
        if H <= 0:
            print(attack_count)
            return
    if H > 0:
        attack_count += math.ceil(H / max_slash)
    print(attack_count)

if __name__ == '__main__':
    main()
