# lista = [1,3,4,6,5]*2
# print("lista completa ", lista)
# print("3 primeros ", lista[:3])
# def generar_matrix_cuadrada(largo:int):
#     matriz = []
#     for i in range(largo):
#         matriz.append([0] * largo)
#     return matriz
# lista_doble = [[0]*8]*8
# lista_doble[0][1] = 2
# matriz_cuadrada = generar_matrix_cuadrada(8)
# matriz_cuadrada[0][1] = 2
# print(lista_doble)
# print(matriz_cuadrada)
# elementos = [1,2,3,4]
# for i, e in enumerate(elementos):
#     if e == 2:
#         del elementos[i]
# print(elementos)
# print(3 in elementos)
# print(10 in elementos)
# elementos.remove(3)
# print(elementos)
# e = [1]
# b = e
# e[0] = 2
# print(e, " ", b)
# import math
# def divisores_de_num(num:int):
#     if (num < 0):
#         return []
#     divisores = [1]
#     for i in range(2, math.ceil(math.sqrt(num))):
#         if num % i == 0:
#             divisores.append(int(i))
#             divisores.append(int(num / i))
#     divisores.append(num)
#     return sorted(divisores)
# print(divisores_de_num(10))
# print(divisores_de_num(12))
# print(divisores_de_num(11))
# print(divisores_de_num(221))
# print(divisores_de_num(38))
# print(divisores_de_num(24))
# print(divisores_de_num(60))
# with open("algo.csv", "r") as archivo:
#     texto = archivo.read()
# print(texto.split("\n"))
# def mSplit(txt:str):
#     return txt.split(",")
# mapeado = list(map(mSplit, texto.split("\n")))
# print(mapeado)

# for i in range(1,10):
#     print(i, end=",")
# n=4
# A = [[0]*n for i in range(n)]
# print(A)
# print(A[1,2])
# for i in range(10,0,-1):
#     print("se jecuta for")

# inf = float('inf')
# if 100000000000 < inf:
#     print("100000000000 < inf")

# out = 'out'
# ha = 'ha'+out
# print(ha)
# x=["o"]
# print(x.append("h"))

# grafo = [[1],[2],[3]]
# e = grafo[1]
# e[0] = 1000
# print(grafo)

# class ListNode():
#     def __init__(self, val:int=0, next=None):
#         self.val = val
#         self.next = next
# def getVal(lista: ListNode | None):
#     if lista == None:
#         return 0
#     return lista.val
# def getNext(lista: ListNode | None):
#     if lista == None:
#         return None
#     return lista.next
# def addTwoNumbers(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
#     resultado = ListNode()
#     inicio = resultado
#     resto = 0
#     while resultado != None:
#         valor = getVal(l1) + getVal(l2) + resto
#         resto = valor >= 10
#         valor -= resto * 10
#         resultado.val = valor # type: ignore
#         l1 = getNext(l1)
#         l2 = getNext(l2)
#         if l1!=None or l2!=None or resto!=0:
#             resultado.next = ListNode() # type: ignore
#         else:
#             resultado.next = None
#         resultado = getNext(resultado)
#     return inicio

# l1= ListNode(2,ListNode(4,ListNode(3)))
# l2= ListNode(5,ListNode(6,ListNode(4)))
# def print_linked_list(list:ListNode | None):
#     if list == None:
#         return
#     if list.next != None:
#         print(list.val,end=" ")
#         print_linked_list(list.next)
#     else:
#         print(list.val)
# print_linked_list(l1)
# print_linked_list(l2)
# result = addTwoNumbers(l1,l2)
# print_linked_list(result)

# prueba_2_l1=ListNode()
# prueba_2_l2=ListNode(7,ListNode(3))
# print_linked_list(prueba_2_l1)
# print_linked_list(prueba_2_l2)
# result = addTwoNumbers(prueba_2_l1,prueba_2_l2)
# print_linked_list(result)

#   sol1, dict
# class Solution:
#     def lengthOfLongestSubstring(self, s: str) -> int:
#         maxLength = 0
#         length = len(s)
#         for i in range(length):
#             chosen = {}
#             for j in range(i, length):
#                 if chosen.get(s[j])==None:
#                     chosen[s[j]] = 1
#                 else: break
#             maxLength = max(maxLength, len(chosen))
#         return maxLength
# sol 2, strings
# class Solution:
#     def lengthOfLongestSubstring(self, s: str) -> int:
#         maxLength = 0
#         length = len(s)
#         for i in range(length):
#             for j in range(i, length):
#                 if s[j] not in s[i:j]:
#                     maxLength = max(maxLength, len(s[i:j+1]))
#                 else: break
#         return maxLength

# s = "asfasdf"
# print(s[0:0],s[0:1])

# a=[1,2]
# b=[3,2]
# print(max(b[0:1],a[0:0])[0])

# def findMedianSortedArrays(nums1: list[int], nums2: list[int]) -> float:
#     l1 = len(nums1)
#     l2 = len(nums2)
#     left1, right1 = 0, l1-1
#     left2, right2 = 0, l2-1
#     length = l1 + l2
#     while right1-left1 + right2-left2 > 1:
#         h1 = (left1 + right1)//2
#         h2 = (left2 + right2)//2
#         if nums1[h1] >= nums2[h2]:
#             if h1+h2+1 > length:
#                 right1 = h1
#             if l1-h1+l2-h2+1 > length:
#                 left2 = h2
#         else: 
#             if len(nums1[0:h1+1])+len(nums2[0:h2]) > length:
#                 right2 = h2
#             if len(nums1[h1+1:l1])+len(nums2[h2:l2]) > length:
#                 left1 = h1
#     return max(nums1[left1:right1],nums2[left2:right2])[0]

# l1,l2=[1,3],[2]
# print(findMedianSortedArrays(l1,l2))

# print(range(10))

# p = [0]
# p[1] = 3
# print(p)

# def comparar(volumenes:dict[str,list[int]]):
#     pass
# i = 0
# paso = 0.5
# array = []
# while i <= 36:
#     array.append(i)
#     i+=paso
# print(array)
# i = 0
# paso = 0.5
# print([i while i < 36, i+=paso])

# a = [1,2,3]
# print(sum(a, key=lamdba a: a*a))
# p = 1
# for i in range(20):
#     p *= (51-i)/(52-i)
# print(1-p, 20/58)

# d = {"uno":1, "dos":2, "tres":3}
# for i in d:
#     print(i)
# print([x for x in d])

def qd(t, qMax):
    if 1 <= t <= 4:
        return qMax * (t-1) / 3
    elif 4 < t <= 7:
        return qMax * (7-t) / 3
    else:
        return 0
def f(V, t, qMax=40, n0=0.1, nMax=0.8, V50=50, k=0.005):
    return qd(t,qMax)*(n0 + (nMax - n0)*V/(V+V50)) - k * V
def v_n_mas1(Vn, deltaT, valorF):
    return Vn + deltaT * valorF
def rungeKutta2(deltaT, qMax=40, n0=0.1, nMax=0.8, V50=50, k=0.005):
    volumen = [0]
    tiempos = [0]
    i = 0
    t = 0
    while t + deltaT <= 36:
        v_n = volumen[i]
        f_n = f(v_n, t, qMax, n0, nMax, V50, k)
        v_nMas1_estrella = v_n + deltaT * f_n
        f_n_estrella = f(v_nMas1_estrella, t + deltaT, qMax, n0, nMax, V50, k)
        v_nMas1 = v_n + (deltaT/2) * (f_n + f_n_estrella)
        volumen.append(v_nMas1)
        t += deltaT
        tiempos.append(t)
        i+=1
    return volumen, tiempos
def rungeKutta4(deltaT, qMax=40, n0=0.1, nMax=0.8, V50=50, k=0.005):
    volumen = [0]
    tiempos = [0]
    i = 0
    t = 0
    while t + deltaT <= 36:
        v_n = volumen[i]
        q1 = deltaT * f(v_n, t, qMax, n0, nMax, V50, k)
        q2 = deltaT * f(v_n + 0.5 * q1, t + deltaT/2, qMax, n0, nMax, V50, k)
        q3 = deltaT * f(v_n + 0.5 * q2, t + deltaT/2, qMax, n0, nMax, V50, k)
        q4 = deltaT * f(v_n + q3, t + deltaT, qMax, n0, nMax, V50, k)
        v_nMas1 =   v_n + (1/6) * (q1 + 2 * q2 + 2 * q3 + q4)
        volumen.append(v_nMas1)
        t += deltaT
        tiempos.append(t)
        i+=1
    return volumen,tiempos
pasos = [2, 1, 0.5, 0.2, 0.1]
rungeKutta2_lista = []
rungeKutta4_lista = []
for i in pasos:
    rungeKutta2_lista.append(rungeKutta2(i)[0])
    rungeKutta4_lista.append(rungeKutta4(i)[0])
# for i in range(len(rungeKutta2_lista)):
#     print(pasos[i],":",rungeKutta2_lista[i])
# for i in range(len(rungeKutta4_lista)):
#     print(pasos[i],":",rungeKutta4_lista[i])
print(rungeKutta2_lista)
print("-------------------------------------")
print(rungeKutta4_lista)