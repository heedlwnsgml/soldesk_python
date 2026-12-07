import os

data = """id, name, pass
1, lee, soldesk1.
2, kim, soldesk2.
3, park, soldesk3."""

def main():
    file =  'test.csv'
    with open(file, 'w') as fd:
        fd.write(data)

    print(open(file).read())

    filecontent = open(file).readlines()
    output = []
    for line in filecontent:
        newline = line.rstrip().split(', ')
        # print(newline)
        if newline[0] == '2':
            newline[2] = 'pass1.'
        output.append(newline)
    print(output)

    file2 = 'test2.csv'
    with open(file2, 'w') as fd:
        for row in output:
            fd.write(', '.join(row) + '\n')

    print("[  OK  ] 변경된 CSV 파일이 저장되었습니다.\n")
    print(open(file2).read())
# output_data = []
# file1_path = os.path.abspath(file1)
# with open(file1_path, 'r') as fd:
#     for line in fd:
#         cols = line.strip().split(',')
#         if cols[0] == '2':
#             cols[2] = 'pass1.'
#         output_data.append(cols)
#
# file2 = 'test2.csv'
# file2_path = os.path.abspath(file2)
#
# with open(file2_path, 'w') as fd:
#     for row in output_data:
#         fd.write(','.join(row) + '\n')
#
# print('[  OK  ] 변경된 CSV 파일이 저장되었습니다.')

if __name__ == '__main__':
    main()