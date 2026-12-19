"""Decorators: functions that add behaviour to other functions."""
import functools
import time
from datetime import datetime


def log_action(func):
    """Print a log line every time the decorated method is called."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        stamp = datetime.now().strftime("%H:%M:%S")
        print(f"[LOG {stamp}] Running: {func.__name__}")
        return func(*args, **kwargs)

    return wrapper


def timer(func):
    """Measure how long a function takes (works for normal and async functions)."""
    import asyncio

    if asyncio.iscoroutinefunction(func):

        @functools.wraps(func)
        async def async_wrapper(*args, **kwargs):
            start = time.perf_counter()
            result = await func(*args, **kwargs)
            print(f"[TIMER] {func.__name__} took {time.perf_counter() - start:.2f}s")
            return result

        return async_wrapper

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"[TIMER] {func.__name__} took {time.perf_counter() - start:.4f}s")
        return result

    return wrapper
