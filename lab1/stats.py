class StationStats:
    __slots__ = ("_min", "_max", "_sum", "_count" )

    def __init__(self, value: int) -> None:
        self._min = value
        self._max = value
        self._sum = value
        self._count = 1

    def update(self, value: int) -> None:
        self._count +=1
        self._sum += value
        if self._min > value:
            self._min = value
        if self._max < value:
            self._max = value

    def merge(self, other: "StationStats") -> None:
        self._min = min(self._min, other._min)
        self._max = max(self._max, other._max)
        self._sum += other._sum
        self._count += other._count

    @property
    def min(self) -> int:
        return self._min

    @property
    def max(self) -> int:
        return self._max

    @property
    def count(self) -> int:
        return self._count

    @property
    def mean(self) -> float:
        mean_int = ((2 * self._sum + self._count) // (2 * self._count))
        return mean_int/10

    def __repr__(self)->str:
        return f"{self.min / 10:.1f};{self.mean:.1f};{self.max / 10:.1f}"




