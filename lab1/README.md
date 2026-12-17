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


### Профилирование версии с классом StationStats

Время выполнения measurements_10m.txt  
Seconds           : 6
Milliseconds      : 508
Время выполнения measurements_100m.txt 
Minutes           : 1
Seconds           : 33
Milliseconds      : 446


cProfile

Ordered by: internal time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    1.275    1.275    2.384    2.384 main.py:4(collect_info)
  1000003    0.242    0.000    0.242    0.000 {method 'get' of 'dict' objects}
   999589    0.236    0.000    0.236    0.000 stats.py:10(update)
  1000000    0.220    0.000    0.220    0.000 {method 'replace' of 'bytes' objects}
  1000000    0.217    0.000    0.217    0.000 {method 'partition' of 'bytes' objects}
  1000000    0.150    0.000    0.150    0.000 {method 'rstrip' of 'bytes' objects}
       14    0.035    0.003    0.035    0.003 {method 'split' of 'bytes' objects}
       16    0.008    0.000    0.008    0.000 {method 'read' of '_io.BufferedReader' objects}
      411    0.003    0.000    0.003    0.000 {built-in method builtins.print}
      411    0.001    0.000    0.001    0.000 stats.py:41(__repr__)
        1    0.001    0.001    2.390    2.390 main.py:1(<module>)
        1    0.000    0.000    0.005    0.005 main.py:39(print_info)
      822    0.000    0.000    0.000    0.000 {method 'decode' of 'bytes' objects}
      411    0.000    0.000    0.000    0.000 stats.py:36(mean)
        1    0.000    0.000    0.000    0.000 {built-in method builtins.sorted}
        2    0.000    0.000    0.000    0.000 {method '__exit__' of '_io._IOBase' objects}
      411    0.000    0.000    0.000    0.000 main.py:40(<lambda>)
        1    0.000    0.000    0.000    0.000 {built-in method _io.open}
        1    0.000    0.000    0.000    0.000 {built-in method _io.open_code}
        3    0.000    0.000    0.000    0.000 {built-in method nt.stat}
      411    0.000    0.000    0.000    0.000 stats.py:24(min)
      411    0.000    0.000    0.000    0.000 stats.py:28(max)
        1    0.000    0.000    0.000    0.000 {built-in method marshal.loads}
      411    0.000    0.000    0.000    0.000 stats.py:4(__init__)
        1    0.000    0.000    0.000    0.000 {built-in method builtins.__build_class__}
        5    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:101(_path_join)
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
        1    0.000    0.000    0.000    0.000 {method 'reconfigure' of '_io.TextIOWrapper' objects}
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1094(get_code)
       15    0.000    0.000    0.000    0.000 {method 'pop' of 'list' objects}
        1    0.000    0.000    0.001    0.001 <frozen importlib._bootstrap>:1358(_find_and_load)
      2/1    0.000    0.000    2.390    2.390 {built-in method builtins.exec}
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1625(find_spec)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:304(acquire)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:74(__new__)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:426(_get_module_lock)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:1240(_find_spec)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1021(exec_module)
        1    0.000    0.000    0.000    0.000 stats.py:1(StationStats)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1523(_get_spec)
        1    0.000    0.000    0.001    0.001 <frozen importlib._bootstrap>:1306(_find_and_load_unlocked)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:911(_load_unlocked)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1215(get_data)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:779(_compile_bytecode)
        2    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:509(cache_from_source)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:733(_init_module_attrs)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:806(module_from_spec)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:830(spec_from_file_location)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:372(release)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1620(_get_spec)
        2    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:137(_path_split)
        3    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:89(_unpack_uint32)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:124(setdefault)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:162(__enter__)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:232(__init__)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:416(__enter__)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:639(_get_cached)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:694(_classify_pyc)
        1    0.000    0.000    0.000    0.000 {built-in method nt.getcwd}
       19    0.000    0.000    0.000    0.000 {built-in method builtins.len}
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:177(_path_isabs)
        1    0.000    0.000    0.000    0.000 stats.py:1(<module>)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1501(_path_importer_cache)
       21    0.000    0.000    0.000    0.000 {method 'endswith' of 'str' objects}
       17    0.000    0.000    0.000    0.000 {method 'rstrip' of 'str' objects}
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:82(remove)
        2    0.000    0.000    0.000    0.000 {built-in method builtins.max}
        6    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:139(<genexpr>)
        1    0.000    0.000    0.000    0.000 {built-in method _imp.is_builtin}
        2    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:480(_call_with_frames_removed)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:420(__exit__)
        7    0.000    0.000    0.000    0.000 {method 'join' of 'str' objects}
       13    0.000    0.000    0.000    0.000 {method 'startswith' of 'str' objects}
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:445(cb)
        9    0.000    0.000    0.000    0.000 {method 'append' of 'list' objects}
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:671(_check_name_wrapper)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1552(find_spec)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:727(_validate_timestamp_pyc)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:79(__init__)
        5    0.000    0.000    0.000    0.000 {method 'rpartition' of 'str' objects}
        6    0.000    0.000    0.000    0.000 {built-in method builtins.getattr}
        3    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:145(_path_stat)
        2    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:632(cached)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:48(_new_module)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:164(_path_isfile)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:982(find_spec)
        3    0.000    0.000    0.000    0.000 {built-in method from_bytes}
        4    0.000    0.000    0.000    0.000 {method 'rfind' of 'str' objects}
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:1128(find_spec)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:173(__exit__)
        1    0.000    0.000    0.000    0.000 {built-in method _imp.find_frozen}
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:190(_path_abspath)
        6    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:491(_verbose_message)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1234(path_stats)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:155(_path_is_mode_type)
        2    0.000    0.000    0.000    0.000 {method '__exit__' of '_thread.RLock' objects}
        1    0.000    0.000    0.000    0.000 {built-in method _thread.allocate_lock}
        1    0.000    0.000    0.000    0.000 {method 'pop' of 'dict' objects}
        3    0.000    0.000    0.000    0.000 {built-in method builtins.isinstance}
        5    0.000    0.000    0.000    0.000 {built-in method _imp.acquire_lock}
        5    0.000    0.000    0.000    0.000 {built-in method _imp.release_lock}
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:67(_relax_case)
        1    0.000    0.000    0.000    0.000 {built-in method _imp._fix_co_filename}
        3    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:1222(__enter__)
        3    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:1226(__exit__)
        2    0.000    0.000    0.000    0.000 {built-in method _thread.get_ident}
        1    0.000    0.000    0.000    0.000 {method 'remove' of 'list' objects}
        1    0.000    0.000    0.000    0.000 {method 'replace' of 'str' objects}
        2    0.000    0.000    0.000    0.000 {built-in method builtins.hasattr}
        1    0.000    0.000    0.000    0.000 {built-in method nt._path_splitroot}
        3    0.000    0.000    0.000    0.000 {built-in method nt.fspath}
        1    0.000    0.000    0.000    0.000 {built-in method __new__ of type object at 0x00007FFE74E248B0}
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:645(parent)
        1    0.000    0.000    0.000    0.000 {built-in method _weakref._remove_dead_weakref}
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:599(__init__)
        1    0.000    0.000    0.000    0.000 <frozen codecs>:189(__init__)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:158(__init__)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:412(__init__)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1018(create_module)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:653(has_location)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1185(__init__)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1210(get_filename)


Timer unit: 1e-07 s

Total time: 4.95096 s
File: E:\python_lab\lab1\main.py
Function: collect_info at line 5

Line #      Hits         Time  Per Hit   % Time  Line Contents
==============================================================
     5                                           @profile
     6                                           def collect_info(file_path: str) -> dict:
     7         1         19.0     19.0      0.0      info = {}
     8                                           
     9         2       2275.0   1137.5      0.0      with open(file_path, "rb") as f:
    10         1         12.0     12.0      0.0          tail = b""
    11                                           
    12        15         49.0      3.3      0.0          while True:
    13        15      97333.0   6488.9      0.2              chunk = f.read(1 << 20)
    14        15        191.0     12.7      0.0              if not chunk:
    15         1          5.0      5.0      0.0                  break
    16                                           
    17        14      33976.0   2426.9      0.1              chunk=tail + chunk
    18        14     484165.0  34583.2      1.0              lines=chunk.split(b"\n")
    19        14        471.0     33.6      0.0              tail=lines.pop()
    20                                           
    21   1000014    3083559.0      3.1      6.2              for line in lines:
    22   1000000    3394428.0      3.4      6.9                  line = line.rstrip(b"\r")
    23                                           
    24   1000000    3091051.0      3.1      6.2                  if not line:
    25                                                               continue
    26                                           
    27   1000000    4473171.0      4.5      9.0                  station_bytes, semicolon, temperature_bytes=line.partition(b";")
    28                                           
    29   1000000    3198318.0      3.2      6.5                  if not station_bytes or not temperature_bytes:
    30                                                               continue
    31   1000000    5420955.0      5.4     10.9                  temperature= int(temperature_bytes.replace(b".", b""))
    32                                           
    33   1000000    4518224.0      4.5      9.1                  station = info.get(station_bytes)
    34   1000000    2990438.0      3.0      6.0                  if station is None:
    35       411      22083.0     53.7      0.0                      info[station_bytes] = StationStats(temperature)
    36                                                           else:
    37    999589   18698831.0     18.7     37.8                      station.update(temperature)
    38                                           
    39         1         12.0     12.0      0.0      return info

  4.95 seconds - E:\python_lab\lab1\main.py:5 - collect_info
