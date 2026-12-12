---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay"
slug: 13-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng (Hà Nội)"
issue: 490
month: "04"
year: 2018
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/490/13-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/photos/header-du-lich.webp' | relative_url }}" alt="Du lịch thế giới qua các bài toán hay">
</figure>

Trong bài kỳ này là lời giải các bài toán được đưa ra trong phần bài tập đề nghị ở Tạp chí TH&TT số 488, tháng 2/2018.

## Bài 18 (AIME 1986)

*Tìm số nguyên dương $n$ lớn nhất sao cho $n^3 + 100$ chia hết cho $n + 10$.*

**Giải.** Đặt $n^3 + 100 = (n^2 + an + b)(n + 10) + c = n^3 + (10 + a)n^2 + (10a + b)n + 10b + c$. Đồng nhất hệ số được $a = -10, b = 100, c = -900$. Theo thuật toán Euclid:
$$n + 10 = \gcd(n^3 + 100, n + 10) = \gcd(-900, n + 10) = \gcd(900, n + 10).$$
Vậy số nguyên dương lớn nhất cần tìm là $n = 890$.

## Bài 19 (PuMAC 2008)

*Đặt $f(x) = x^{x^{x^x}}$. Tìm hai chữ số tận cùng của số $f(17) + f(18) + f(19) + f(20)$.*

**Giải.** Tính từng số hạng theo môđun $100$ (kết hợp $\bmod 4$ và $\bmod 25$):
- $f(20) = 20^{20^{20^{20}}} \equiv 0 \pmod{100}$.
- Với $f(19)$: $19 \equiv -1 \pmod 4 \Rightarrow f(19) \equiv -1 \pmod 4$ (1). Vì $19 \equiv -1 \pmod{20}$ nên $19^{19^{19}} = 20k - 1$. Theo định lý Euler, $19^{\varphi(25)} = 19^{20} \equiv 1 \pmod{25}$, nên $f(19) \equiv 19^{-1} \equiv 4 \pmod{25}$ (2). Từ (1) và (2) theo định lý phần dư Trung Hoa suy ra $f(19) \equiv 79 \pmod{100}$.
- Với $f(18)$: $18^2 \equiv 0 \pmod 4 \Rightarrow f(18) \equiv 0 \pmod 4$; và $18^2 \equiv -1 \pmod{25} \Rightarrow 18^4 \equiv 1 \pmod{25} \Rightarrow f(18) \equiv 1 \pmod{25}$. Do đó $f(18) \equiv 76 \pmod{100}$.
- Với $f(17)$: $17 \equiv 1 \pmod 4 \Rightarrow f(17) \equiv 1 \pmod 4$ (3). Vì $17^4 \equiv 1 \pmod{20}$ nên $17^{17^{17}} \equiv 17 \pmod{20}$. Ta có $17^{20} \equiv 1 \pmod{25}$, nên $f(17) \equiv 17^{17} = 17 \cdot 17^{16} \equiv 17 \cdot 6 \equiv 2 \pmod{25}$ (4). Từ (3) và (4) suy ra $f(17) \equiv 77 \pmod{100}$.

Cộng các kết quả:
$$f(17) + f(18) + f(19) + f(20) \equiv 77 + 76 + 79 + 0 = 232 \equiv 32 \pmod{100}.$$
Vậy hai chữ số cuối của tổng là $32$.

## BÀI TẬP ĐỀ NGHỊ

**Bài 20.** Chứng minh rằng với mỗi số nguyên dương $n$, ta có thể tìm được một tập gồm $n$ số nguyên liên tiếp sao cho không số nào trong chúng là lũy thừa của một số nguyên tố.
