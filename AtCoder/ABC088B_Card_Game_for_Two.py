import sys
def main():
    N = int(sys.stdin.readline())
    cards = list(map(int, sys.stdin.readline().split()))
    cards.sort(reverse=True)
    alice_score = 0
    bob_score = 0
    for i in range(N):
        if i%2== 0:
            alice_score += cards[i]
        else:
            bob_score += cards[i]
    print(alice_score - bob_score)

if __name__ == '__main__':
    main()