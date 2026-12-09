"""Exact rational arithmetic checks for the frozen 7201e90 manuscript.
These checks are NOT a proof of the geometric estimates.
"""
from fractions import Fraction as Q
assert Q(17,8)-Q(1,2)-Q(1,6)==Q(35,24)
assert 1+Q(17,8)==Q(25,8)
assert Q(13,6)-Q(1,8)/3==Q(17,8)
assert Q(1,6)-Q(1,8)/3==Q(1,8)
assert 3-Q(2,7)*Q(7,2)==2
assert Q(1,8)+Q(1,16)*Q(3,4)==Q(11,64)<Q(2,7)
assert Q(1,16)*Q(1,4)==Q(1,64)
for b in (Q(1,8), Q(2,7)):
    assert Q(28,13)-Q(5,13)*b-(Q(13,6)-b/3)==-Q(1,78)-Q(2,39)*b<0
    assert Q(15,7)-Q(9,28)*b-(Q(13,6)-b/3)==-Q(1,42)+b/84<0
    assert Q(3,7)-Q(27,28)*b>=Q(15,98)>0
assert Q(1,9)>Q(4,37)
z=Q(1,23)
b=(Q(1,2)-z)/(4-2*z)
assert b==Q(7,60)
assert Q(4,3)+b==Q(29,20)
print('All exact exponent assertions passed. No geometric or priority claim is certified by this script.')
