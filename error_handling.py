# try:
#     a=20
#     print(a)
# except Exception as e:
#     print(e)

try:
    a=1
    b=2
    print(b/a)
except ZeroDivisionError as e:
    print(e)
except Exception as e:
    print(e)
else:
    print('program running')
finally:
    print('its a clean up function')

# if(3<4):
#     raise ValueError('cannot allowed less')

