; Проверка команды сложения: add B кладёт на стек mem[B] + x,
; где x - элемент, снятый с вершины стека.
; Исходные данные: mem[1000] = 25, mem[1001] = 100
; Результаты:      mem[1200] = 42, mem[1201] = 125, mem[1202] = 130

; Исходные данные
load_const 1000
load_const 25
store 0
load_const 1000
load_const 100
store 1

; mem[1200] = 17 + mem[1000] = 42
load_const 1200
load_const 17
add 1000
store 0

; mem[1201] = mem[1001] + mem[1000] = 125
load_const 1201
load_const 1000
load 1
add 1000
store 0

; mem[1202] = 5 + mem[1000] + mem[1001] = 130
load_const 1202
load_const 5
add 1000
add 1001
store 0
