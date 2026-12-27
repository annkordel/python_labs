import os
from multiprocessing import Pool
import sys

from stats import StationStats
sys.stdout.reconfigure(encoding='utf-8')
AM_OF_PROCESSES = 4
def split(file_path: str, num_of_parts: int):
    size_of_file = os.path.getsize(file_path)

    step = size_of_file // num_of_parts
    ranges = []
    start_of_range = 0

    with open(file_path, "rb") as f:
        for i in range(1, num_of_parts):
            pos = i * step
            f.seek(pos)
            line = f.readline()
            end_of_range = pos + len(line)
            ranges.append((start_of_range, end_of_range))
            start_of_range = end_of_range

    ranges.append((start_of_range, size_of_file))
    return ranges


def collect_info(file_path: str, start: int, end: int) -> dict:
    info = {}

    with open(file_path, "rb") as f:
        f.seek(start)
        tail = b""
        read_total = 0

        while read_total < end - start:
            read_size = min(1 << 20, end - start - read_total)
            chunk = f.read(read_size)
            if not chunk:
                break
            read_total += len(chunk)

            chunk=tail + chunk
            lines=chunk.split(b"\n")
            tail=lines.pop()

            for line in lines:
                line = line.rstrip(b"\r")

                if not line:
                    continue

                station_bytes, semicolon, temperature_bytes=line.partition(b";")

                if not station_bytes or not temperature_bytes:
                    continue
                temperature= int(temperature_bytes.replace(b".", b""))

                station = info.get(station_bytes)
                if station is None:
                    info[station_bytes] = StationStats(temperature)
                else:
                    station.update(temperature)

    return info

def tuple_unpack(args):
    file_path, (start, end) = args
    return collect_info(file_path, start, end)

def merge_dicts(dicts):
    result = {}
    for d in dicts:
        for station, stats in d.items():
            existing = result.get(station)
            if existing is None:
                result[station] = stats
            else:
                existing.merge(stats)
    return result

def collect_info_parallel(file_path: str, am_of_proc: int = AM_OF_PROCESSES) -> dict:
    ranges = split(file_path, am_of_proc)
    with Pool(processes=am_of_proc) as pool:
        partial_dicts = pool.map(tuple_unpack,
            ((file_path, r) for r in ranges)
        )
    return merge_dicts(partial_dicts)

def print_info(info: dict) -> None:
    for station_bytes in sorted(info, key=lambda x: x.decode("utf-8", errors="ignore")):
        station = station_bytes.decode("utf-8", errors="ignore")
        print(f"{station};{info[station_bytes]}")

if __name__ == "__main__":
    if len(sys.argv) !=2:
        print("Ошибка: файл не передан", file=sys.stderr)
        sys.exit(1)
    else:
        try:
            file_path=sys.argv[1]
            print_info(collect_info_parallel(file_path))
        except FileNotFoundError:
            print("Ошибка: файл не найден", file=sys.stderr)
            sys.exit(1)