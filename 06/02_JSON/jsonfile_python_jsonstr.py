def main():
    import json

    infile = 'seoul.json'
    outfile = 'busan.json'

    fd = open(infile)
    data=json.load(fd)
    print(data)

    data['population'] = 9600000
    print(data)

    fd2 = open(outfile, 'w')
    json.dump(data, fd2)

    fd2.close()
    fd.close()

if __name__ == '__main__':
    main()