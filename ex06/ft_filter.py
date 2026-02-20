def ft_filter(function, iterable):
    """filter(function or None, iterable) --> filter object\n
Return an iterator yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true."""
    if function:
        new_iterable = [item for item in iterable if function(item)]
        for item in new_iterable:
            yield item
    else:
        new_iterable = [item for item in iterable if item]
        for item in new_iterable:
            yield item
