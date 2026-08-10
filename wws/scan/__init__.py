import wws.logging as wl

def wsl_getter(*args, **kwargs):
    wl.info(f"------ GET {args[0]}--------")
    if 'headers' in kwargs:
        kwargs['headers'] = {**kwargs['headers'], **{'user-agent': user_agent}}
    else:
        kwargs['headers'] = {'user-agent': user_agent}
    return get(args[0], kwargs)