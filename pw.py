#! python3
# pw.py - An insecure password locker program

PASSWORDS = {'email': 'f8snthonetuhnsthnhtnogggmtanc',
             'blog': 'Vma89939tginogbbbbFTHHtamkk',
             'luggage': '12345'}

import sys, pyperclip

if len(sys.argv) < 2:
    print('Usage: python pw.py [account] - copy account password')
    sys.exit()

account = sys.argv[1]  # first command line arg is the account name

if account in PASSWORDS:
    pyperclip.copy(PASSWORDS[account])
    print('Password for {0} copied to clipboard'.format(account))
else:
    print('Ther is no account name {0}'.format(account))
