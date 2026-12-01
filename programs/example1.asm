; Пример 1: числа от 0 до 9, векторы рядом
; Поэлементное сложение вектора длины 10 с числом 148.
; Исходный вектор: 1000..1009, результат: 1010..1019

; 1. Записываем исходный вектор в память
load_const 1000
load_const 0
store 0
load_const 1000
load_const 1
store 1
load_const 1000
load_const 2
store 2
load_const 1000
load_const 3
store 3
load_const 1000
load_const 4
store 4
load_const 1000
load_const 5
store 5
load_const 1000
load_const 6
store 6
load_const 1000
load_const 7
store 7
load_const 1000
load_const 8
store 8
load_const 1000
load_const 9
store 9

; 2. res[i] = vec[i] + 148: адрес результата, число 148,
;    add vec[i], store i
load_const 1010
load_const 148
add 1000
store 0
load_const 1010
load_const 148
add 1001
store 1
load_const 1010
load_const 148
add 1002
store 2
load_const 1010
load_const 148
add 1003
store 3
load_const 1010
load_const 148
add 1004
store 4
load_const 1010
load_const 148
add 1005
store 5
load_const 1010
load_const 148
add 1006
store 6
load_const 1010
load_const 148
add 1007
store 7
load_const 1010
load_const 148
add 1008
store 8
load_const 1010
load_const 148
add 1009
store 9
