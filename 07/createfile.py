import os

data = """반갑습니다. 
python 개발자 여러분 한살 더 드셨죠!
올 한해는... 행복한 가득한 한해가 되었으면 합니다.
"""
def main():
    filename = '/home/soldesk/test/test.txt'

    if os.path.isdir('/home/soldesk/test') == False:
        os.mkdir('/home/soldesk/test')

    with open(filename, 'r+') as fd:
        fd.write(data)
        fd.seek(0)
        print(fd.read())

    if os.path.isdir('home/soldesk/test') == True:
        os.remove(filename)

if __name__ == '__main__':
    main()
