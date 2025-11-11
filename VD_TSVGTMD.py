def my_print(s, new_line = True):
    if new_line:
        print(s)
    else:
        print( s, end='')
    my_print('Các bạn thân mến,')
    my_print(' Ngày mai là sinh nhật mình,', False)
    my_print(' thân mời các bạn đến dự tại nhà mình.')
    my_print(' Rất vui được gặp các bạn lúc 12h00,', new_line = False)
    my_print(' tại nhà mình.')
    my_print(' Thân.')