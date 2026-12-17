### Профилирование исходной версии
Время выполнения measurements_10m.txt  Milliseconds      : 36
Время выполнения measurements_100m.txt                        
Minutes           : 1
Seconds           : 35
Milliseconds      : 323

cProfile

   Ordered by: internal time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    1.492    1.492    2.320    2.320 main.py:3(collect_information)
  1000000    0.296    0.000    0.296    0.000 {method 'partition' of 'bytes' objects}
  1000000    0.272    0.000    0.272    0.000 {method 'replace' of 'bytes' objects}
  1000000    0.199    0.000    0.199    0.000 {method 'rstrip' of 'bytes' objects}
       14    0.048    0.003    0.048    0.003 {method 'split' of 'bytes' objects}
       15    0.012    0.001    0.012    0.001 {method 'read' of '_io.BufferedReader' objects}
      411    0.006    0.000    0.006    0.000 {built-in method builtins.print}
        1    0.001    0.001    0.007    0.007 main.py:43(print_information)
        1    0.001    0.001    2.327    2.327 main.py:1(<module>)
      822    0.000    0.000    0.000    0.000 {method 'decode' of 'bytes' objects}
        1    0.000    0.000    0.000    0.000 {built-in method builtins.sorted}
      411    0.000    0.000    0.000    0.000 main.py:44(<lambda>)
        1    0.000    0.000    0.000    0.000 {built-in method _io.open}
       14    0.000    0.000    0.000    0.000 {method 'pop' of 'list' objects}
        1    0.000    0.000    0.000    0.000 {method '__exit__' of '_io._IOBase' objects}
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
        1    0.000    0.000    0.000    0.000 {method 'reconfigure' of '_io.TextIOWrapper' objects}
        1    0.000    0.000    2.327    2.327 {built-in method builtins.exec}
        1    0.000    0.000    0.000    0.000 <frozen codecs>:189(__init__)
        1    0.000    0.000    0.000    0.000 {built-in method builtins.len}


Timer unit: 1e-07 s

Total time: 5.30264 s
File: E:\python_lab\lab1\main.py
Function: collect_information at line 5

Line #      Hits         Time  Per Hit   % Time  Line Contents
==============================================================
     5                                           @profile
     6                                           def collect_information(file_path: str) -> dict:
     7         1          9.0      9.0      0.0      information = {}
     8                                           
     9         2       1501.0    750.5      0.0      with open(file_path, "rb") as f:
    10         1          5.0      5.0      0.0          tail = b""
    11                                           
    12        15         78.0      5.2      0.0          while True:
    13        15     103292.0   6886.1      0.2              chunk = f.read(1 << 20)
    14        15        270.0     18.0      0.0              if not chunk:
    15         1          8.0      8.0      0.0                  break
    16                                           
    17        14      42201.0   3014.4      0.1              chunk=tail + chunk
    18        14     555725.0  39694.6      1.0              lines=chunk.split(b"\n")
    19        14        591.0     42.2      0.0              tail=lines.pop()
    20                                           
    21   1000014    3601176.0      3.6      6.8              for line in lines:
    22   1000000    4003199.0      4.0      7.5                  line = line.rstrip(b"\r")
    23                                           
    24   1000000    3748012.0      3.7      7.1                  if not line:
    25                                                               continue
    26                                           
    27   1000000    5189226.0      5.2      9.8                  station_bytes, semicolon, temperature_bytes=line.partition(b";")
    28                                           
    29   1000000    3737366.0      3.7      7.0                  if not station_bytes or not temperature_bytes:
    30                                                               continue
    31   1000000    6393855.0      6.4     12.1                  temperature= int(temperature_bytes.replace(b".", b""))
    32                                           
    33   1000000    4669758.0      4.7      8.8                  if station_bytes not in information :
    34       411       2480.0      6.0      0.0                      information[station_bytes]=[temperature, temperature, 1, temperature]
    35                                                           else:
    36    999589    4589414.0      4.6      8.7                      inf_of_station = information[station_bytes]
    37    999589    4694977.0      4.7      8.9                      inf_of_station[1]+=temperature
    38    999589    4169501.0      4.2      7.9                      inf_of_station[2]+=1
    39    999589    3782613.0      3.8      7.1                      if inf_of_station[0]> temperature:
    40      3017      11498.0      3.8      0.0                          inf_of_station[0]=temperature
    41    999589    3699923.0      3.7      7.0                      if inf_of_station[3]<temperature:
    42      3060      12271.0      4.0      0.0                          inf_of_station[3]=temperature
    43                                           
    44         1      17500.0  17500.0      0.0      return information

  5.30 seconds - E:\python_lab\lab1\main.py:5 - collect_information
