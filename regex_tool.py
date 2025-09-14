import  re
import sys


def find_month(month_pattern, filename):
    print(re.search(month_pattern, filename, re.IGNORECASE))


if __name__ == '__main__':
    find_month('май', 'Май 2025.xlsx')