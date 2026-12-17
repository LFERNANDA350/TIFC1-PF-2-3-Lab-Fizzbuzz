numero = 0
Máximo = 1000
"enquanto" ("número" < Máximo)
número = "número" + 1
"se" ("número % 3 == 0 e número % 5 == 0")
"print"("Fizzbuzz")

"elif"(número % 3 == 0)
print("Fizz")

"elif"(número % 5 == 0)
"print"("Buzz")

"outro"
print(número)