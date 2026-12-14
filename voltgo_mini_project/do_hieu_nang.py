from collections import deque
from timeit import timeit
from ctdl import LinkedQueue


def do_hieu_nang(cac_n):
    ket_qua = []
    for n in cac_n:
        du_lieu_list = list(range(n))
        hang_lien_ket = LinkedQueue()
        for value in range(n):
            hang_lien_ket.enqueue(value)
        hang_deque = deque(range(n))

        ms_list = timeit(lambda: du_lieu_list.pop(0), number=1) * 1000
        ms_linked = timeit(lambda: hang_lien_ket.dequeue(), number=1) * 1000
        ms_deque = timeit(lambda: hang_deque.popleft(), number=1) * 1000
        ket_qua.append((n, round(ms_list, 1), round(ms_linked, 1), round(ms_deque, 1)))
    return ket_qua


if __name__ == "__main__":
    for dong in do_hieu_nang([20000, 40000, 80000]):
        print(dong)
