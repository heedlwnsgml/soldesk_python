def help():
    help_msg="""
    Commands may be abbreviated.  Commands are:

    !           debug       mdir        sendport    site
    $           dir         mget        put         size
    account     disconnect  mkdir       pwd         status
    append      exit        mls         quit        struct
    ascii       form        mode        quote       system
    bell        get         modtime     recv        sunique
    binary      glob        mput        reget       tenex
    bye         hash        newer       rstatus     tick
    case        help        nmap        rhelp       trace
    cd          idle        nlist       rename      type
    cdup        image       ntrans      reset       user
    chmod       lcd         open        restart     umask
    close       ls          prompt      rmdir       verbose
    cr          macdef      passive     runique     ?
    delete      mdelete     proxy       send
    """
    print(help_msg)

def ls():
    pass

def error():
    print('?Invalid command')
    pass

while True:
    cmd = input('ftp> ')
    if cmd == 'exit' or cmd == 'quit' or cmd == 'q':
        break
    elif cmd == 'help':
        help()
    elif cmd == 'ls':
        ls()
    else:
        error()