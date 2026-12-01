; Пример 3: граничные и разные значения
; Поэлементное сложение вектора длины 10 с числом 148.
; Исходный вектор: 4000..4009, результат: 8000..8009

; 1. Записываем исходный вектор в память
load_const 4000
load_const 524287
store 0
load_const 4000
load_const 0
store 1
load_const 4000
load_const 1
store 2
load_const 4000
load_const 100000
store 3
load_const 4000
load_const 148
store 4
load_const 4000
load_const 7
store 5
load_const 4000
load_const 77
store 6
load_const 4000
load_const 777
store 7
load_const 4000
load_const 7777
store 8
load_const 4000
load_const 77777
store 9

; 2. res[i] = vec[i] + 148: адрес результата, число 148,
;    add vec[i], store i
load_const 8000
load_const 148
add 4000
store 0
load_const 8000
load_const 148
add 4001
store 1
load_const 8000
load_const 148
add 4002
store 2
load_const 8000
load_const 148
add 4003
store 3
load_const 8000
load_const 148
add 4004
store 4
load_const 8000
load_const 148
add 4005
store 5
load_const 8000
load_const 148
add 4006
store 6
load_const 8000
load_const 148
add 4007
store 7
load_const 8000
load_const 148
add 4008
store 8
load_const 8000
load_const 148
add 4009
store 9
