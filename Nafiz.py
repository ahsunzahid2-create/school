team_spain=240
team_argentina= 271
team_Portugal=256
team_Brazil=203
team_Germany=193
team_France=256

mout=(team_spain+team_argentina+team_Portugal+team_Brazil+team_Germany+team_France)
average=(mout/6)

print(f'Total:{mout}')
print(f'Average:{average}')




stars=2*mout
print(f'Reawards are :{stars}stars')

box=stars/25
remains = stars%25
last_week = 12322

print(f'Total box {box}')
print(f"Remains:{remains}")

print(f'Better:',mout>last_week)
print('Same',mout==last_week)
print('Low',mout<last_week)

mout += 123
print('After bonus point',mout)
mout-= 121
print('After missing taks',mout)

stars=2*mout
box=stars/25
remains = stars%25
print('Total box:', box)