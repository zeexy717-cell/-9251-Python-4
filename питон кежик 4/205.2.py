tst1 = 'abc'
tst2 = 'def'

def func1(txt):
    return txt.upper()
	
def func2(txt1, txt2):
    pass

res = func2(func1(tst1), tst2)
print(res)