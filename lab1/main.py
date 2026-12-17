import sys
from stats import StationStats
sys.stdout.reconfigure(encoding='utf-8')
def collect_info(file_path: str) -> dict:
    info = {}

    with open(file_path, "rb") as f:
        tail = b""

        while True:
            chunk = f.read(1 << 20)
            if not chunk:
                break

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
                    if temperature < station._min:
                        station._min = temperature
                    if temperature > station._max:
                        station._max = temperature
                    station._sum += temperature
                    station._count += 1

    return info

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
            print_info(collect_info(file_path))
        except FileNotFoundError:
            print("Ошибка: файл не найден", file=sys.stderr)
            sys.exit(1)