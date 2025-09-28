import hashlib
import time

# function to calculate control digit
def calc_ctrl(iin11):
    if len(iin11) != 11 or not iin11.isdigit():
        return None
    arr = [int(x) for x in iin11]

    # first pass
    w1 = [1,2,3,4,5,6,7,8,9,10,11]
    s1 = 0
    for i in range(11):
        s1 += arr[i] * w1[i]
    c1 = s1 // 11
    k1 = s1 - c1 * 11
    if k1 < 10:
        return k1

    # second pass
    w2 = [3,4,5,6,7,8,9,10,11,1,2]
    s2 = 0
    for i in range(11):
        s2 += arr[i] * w2[i]
    c2 = s2 // 11
    k2 = s2 - c2 * 11
    if k2 < 10:
        return k2

    return None

# function to find sha256 hash with prefix
def find_hash(iin_pref, prefix='00', max_try=1000000):
    start = time.time()
    for i in range(max_try):
        cand = iin_pref + str(i)
        h = hashlib.sha256(cand.encode('utf-8')).hexdigest()
        if h.startswith(prefix):
            return cand, h, i+1, time.time() - start
    return None, None, max_try, time.time() - start

if __name__ == "__main__":
    # put your full 12-digit IIN here
    my_iin = "123456789012"  # replace with your IIN

    first11 = my_iin[:11]
    last_digit = int(my_iin[11])
    calc = calc_ctrl(first11)

    print("My IIN:", my_iin)
    print("First 11 digits:", first11)
    print("Calculated control digit:", calc)
    print("Last digit in IIN:", last_digit)

    if calc == last_digit:
        print("OK - matches")
    else:
        print("NOT match")

    # Lab 2: SHA256 search
    found = find_hash(first11, prefix='00', max_try=1000000)
    print("SHA256 search result:", found)
