def outer():
    def inner():
        print(a)
        print('hello')
    inner()
    print('shradha')
outer()
print('how are you')