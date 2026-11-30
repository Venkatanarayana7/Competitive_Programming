def idship():
    char = input().lower()
    id_ship = {"b":"BattleShip", "c":"Cruiser", "d":"Destroyer", "f":"Frigate"}
    if char in id_ship:
        print(id_ship[char])
    
    
    
n = int(input())
for i in range(n):
    idship()