; Пример 2: большие числа
; Поэлементное сложение вектора длины 10 с числом 148.
; Исходный вектор: 2000..2009, результат: 3000..3009

; 1. Записываем исходный вектор в память
load_const 2000
load_const 1000
store 0
load_const 2000
load_const 2000
store 1
load_const 2000
load_const 3000
store 2
load_const 2000
load_const 4000
store 3
load_const 2000
load_const 5000
store 4
load_const 2000
load_const 6000
store 5
load_const 2000
load_const 7000
store 6
load_const 2000
load_const 8000
store 7
load_const 2000
load_const 9000
store 8
load_const 2000
load_const 10000
store 9

; 2. res[i] = vec[i] + 148: адрес результата, число 148,
;    add vec[i], store i
load_const 3000
load_const 148
add 2000
store 0
load_const 3000
load_const 148
add 2001
store 1
load_const 3000
load_const 148
add 2002
store 2
load_const 3000
load_const 148
add 2003
store 3
load_const 3000
load_const 148
add 2004
store 4
load_const 3000
load_const 148
add 2005
store 5
load_const 3000
load_const 148
add 2006
store 6
load_const 3000
load_const 148
add 2007
store 7
load_const 3000
load_const 148
add 2008
store 8
load_const 3000
load_const 148
add 2009
store 9
