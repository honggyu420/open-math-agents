"""Check the small-total table entries used to glue the two hereditary domains."""
from itertools import product
from seven_wave_selector import TABLE


def main():
    checked=0
    for digits in product(range(5),repeat=5):
        key=0
        for b in digits:
            key=15*key+b
        assert TABLE[key]==1
        checked+=1
    assert checked==3125
    print('All',checked,'small-total five-gap addresses continue waiting.')


if __name__=='__main__':
    main()
