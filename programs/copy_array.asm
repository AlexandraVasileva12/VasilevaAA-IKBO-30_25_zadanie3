; Копирование массива из 5 элементов: 1000..1004 -> 1100..1104
; Запись: load_const <адрес>, load_const <значение>, store <смещение>
; Копирование: load_const <куда>, load_const <откуда>, load i, store i

; 1. Заполняем исходный массив значениями 11, 22, 33, 44, 55
load_const 1000
load_const 11
store 0
load_const 1000
load_const 22
store 1
load_const 1000
load_const 33
store 2
load_const 1000
load_const 44
store 3
load_const 1000
load_const 55
store 4

; 2. Копируем элементы по одному
load_const 1100
load_const 1000
load 0
store 0
load_const 1100
load_const 1000
load 1
store 1
load_const 1100
load_const 1000
load 2
store 2
load_const 1100
load_const 1000
load 3
store 3
load_const 1100
load_const 1000
load 4
store 4
