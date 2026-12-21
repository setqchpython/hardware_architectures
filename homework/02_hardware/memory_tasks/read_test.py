"""Чтение временного файла в macOS. Запуск из папки работы."""
import fcntl
import os
import random
import statistics
import tempfile
import time

size = 64 * 1024**2
with tempfile.TemporaryFile(dir=".") as f:
    fcntl.fcntl(f.fileno(), fcntl.F_NOCACHE, 1)
    for _ in range(64):
        f.write(os.urandom(1024**2))
    f.flush()
    fd = f.fileno()
    os.fsync(fd)
    fcntl.fcntl(fd, fcntl.F_NOCACHE, 1)
    for block in (1048576, 4096):
        offsets = list(range(0, size, block))
        if block == 4096:
            random.Random(25).shuffle(offsets)
            offsets = offsets[:2048]
        times = []
        for _ in range(3):
            start = time.perf_counter()
            for offset in offsets:
                if len(os.pread(fd, block, offset)) != block:
                    raise IOError("Неполное чтение")
            times.append(time.perf_counter() - start)
        rate = len(offsets) / statistics.median(times)
        print(block, [round(t, 5) for t in times], round(rate), round(rate * block / 2**20, 2))
