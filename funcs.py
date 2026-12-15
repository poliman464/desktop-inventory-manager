#----- General -----#

def iv_int (par, msg, emsg):

    while True:
        try:
            var = int(input(msg))
            if var >= par:
                return var
        except ValueError:
            pass
        print(emsg)

def iv_float (par, msg, emsg):

    while True:
        try:
            var = float(input(msg))
            if var >= par:
                return var
        except ValueError:
            pass
        print(emsg)

def iv_str (msg, emsg):

    while True:
        us_str = input(msg).strip()
        if us_str:
            return us_str
        print(emsg)

"""
def verify_existence (vec, par):

    cond = False

    while i < ce and par != vec[i]:
        i += 1

    if i == ce:
        i = -1

    return i
"""

#----- General -----#