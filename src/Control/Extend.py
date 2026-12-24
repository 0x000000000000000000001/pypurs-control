# pypurs: raw
def arrayExtend(f):
    def _g(xs):
        return [f(xs[i:]) for i in range(len(xs))]

    return _g
