; Тестовая задача (вариант 5)
; Поэлементное сложение вектора длины 10 с числом 148.
; Исходный вектор: 1000..1009, результат: 1100..1109

; 1. Записываем исходный вектор в память
load_const 1000
load_const 3
store 0
load_const 1000
load_const 14
store 1
load_const 1000
load_const 15
store 2
load_const 1000
load_const 92
store 3
load_const 1000
load_const 65
store 4
load_const 1000
load_const 35
store 5
load_const 1000
load_const 89
store 6
load_const 1000
load_const 79
store 7
load_const 1000
load_const 32
store 8
load_const 1000
load_const 38
store 9

; 2. res[i] = vec[i] + 148: адрес результата, число 148,
;    add vec[i], store i
load_const 1100
load_const 148
add 1000
store 0
load_const 1100
load_const 148
add 1001
store 1
load_const 1100
load_const 148
add 1002
store 2
load_const 1100
load_const 148
add 1003
store 3
load_const 1100
load_const 148
add 1004
store 4
load_const 1100
load_const 148
add 1005
store 5
load_const 1100
load_const 148
add 1006
store 6
load_const 1100
load_const 148
add 1007
store 7
load_const 1100
load_const 148
add 1008
store 8
load_const 1100
load_const 148
add 1009
store 9
