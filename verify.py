from fractions import Fraction as Q
assert sum((Q((-1)**(n+1),n) for n in range(1,4)),Q())==Q(5,6)
assert 12+4+Q(4,3)==Q(52,3)
for n in [1,2,3,10,100]:
    total=sum((Q(1,k*(k+2)) for k in range(1,n+1)),Q())
    formula=Q(3,4)-Q(1,2*(n+1))-Q(1,2*(n+2))
    assert total==formula
    print('n',n,'S_n',total,'formula',formula)
assert Q(54,100)/(1-Q(1,100))==Q(6,11)
print('PASS: exact rational sums')
