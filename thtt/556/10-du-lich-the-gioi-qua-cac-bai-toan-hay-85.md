---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay – Giải bài toán 85 – Đề bài toán 87"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-85"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng, Khánh Hữu"
issue: 556
month: 10
year: 2023
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/556/du-lich-the-gioi-qua-cac-bai-toan-hay-85/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Biểu trưng chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 85 (IMO 1990)

**BÀI TOÁN 85 (IMO 1990).** *Tìm tất cả các số nguyên $n > 1$ sao cho $\dfrac{2^n + 1}{n^2}$ là một số nguyên.*

**Lời giải.** Vì $2^n + 1$ là số lẻ và $2^n + 1 \ \vdots\ n^2$ nên $n$ là số lẻ.

Xét $n$ lẻ, $n \ge 3$. Gọi $p$ là ước nguyên tố nhỏ nhất của $n$ thì $p \ge 3$ và $2^n + 1 \ \vdots\ p$ hay $2^n \equiv -1 \pmod{p}$.

Gọi $i$ là số tự nhiên nhỏ nhất sao cho $2^i \equiv -1 \pmod{p}$. Từ $2^{p-1} \equiv 1 \pmod{p}$ suy ra $i < p - 1$. Đặt $n = ki + r$ với $0 \le r \le i - 1$. Ta có:

$$2^n = 2^{ki} \cdot 2^r \equiv (-1)^k \cdot 2^r \pmod{p}.$$

Nếu $k$ chẵn thì $2^r \equiv 2^n \equiv -1 \pmod{p}$. Suy ra $r = 0$ và $2 \equiv 0 \pmod{p}$, trái với điều ở trên là $p \ge 3$.

Vậy $k$ lẻ và $2^r \equiv 1 \pmod{p}$. Ta chứng tỏ rằng $r = 0$.

Giả sử $r > 0$, đặt $i = r + d$ với $1 \le d < i$. Ta có:

$$2^d \equiv 2^r \cdot 2^d \equiv 2^i \equiv -1 \pmod{p}.$$

Điều này mâu thuẫn với việc chọn $i$. Vậy $r = 0$ và $n = ki$ và $n \ \vdots\ i$. Vì $i < p$ và $p$ là ước nguyên tố nhỏ nhất của $n$ nên $i = 1$. Suy ra $2 + 1 \ \vdots\ p$. Vậy ta được $p = 3$.

Đặt $n = 3^k \cdot d$ với $k \ge 1$ và $(d; 3) = 1$. Ta sẽ chứng minh $k = 1$. Giả sử $k \ge 2$.

Vì $2^n + 1 \ \vdots\ n^2$ nên $(3 - 1)^n + 1 \ \vdots\ 3^{2k}$. Suy ra:

$$3^{k+1} \cdot d - \sum_{h=2}^{k+1} (-1)^h \cdot C_n^h 3^h \text{ chia hết cho } 3^{k+2}.$$

Lưu ý rằng số mũ của $3$ trong phân tích của $h!$ nhỏ hơn $\frac{h}{2}$; còn số mũ của $3$ trong phân tích của $3^h \cdot C_n^h$ lớn hơn $k + \frac{h}{2}$, từ đó $3^h \cdot C_n^h \ \vdots\ 3^{k+2}$ với $h \ge 2$.

Suy ra $3^{k+1} \cdot d \ \vdots\ 3^{k+2}$, điều này vô lý. Vậy $k = 1$ và $n = 3d$. Ta chứng tỏ rằng $n = 3$. Giả sử $d \ne 1$. Gọi $q$ là ước nguyên tố nhỏ nhất của $d$. Vì $d$ lẻ và $(d; 3) = 1$ nên $q \ge 5$ và $2^n + 1 \ \vdots\ q$. Gọi $j$ là số tự nhiên nhỏ nhất mà $2^j \equiv -1 \pmod{q}$. Theo định lý Fermat bé ta có $j < q - 1$.

Lập luận tương tự như phần trên ta được $n \ \vdots\ j$.

Vì $n = 3d$, $(3; d) = 1$, $j < q - 1$, trong đó $q$ là ước nguyên tố nhỏ nhất của $d$ nên $j = 1$ hoặc $j = 3$.

Do $2^j \equiv -1 \pmod{q}$ nên suy ra $3 \ \vdots\ q$ hoặc $9 \ \vdots\ q$. Vậy $q = 3$, điều này mâu thuẫn với $q \ge 5$. Suy ra $d = 1$.

Vậy $n = 3$. Thử lại, với $n = 3$ thì $\dfrac{2^3 + 1}{3^2} = 1 \in \mathbb{Z}$.

**Kết luận:** $n = 3$ là số nguyên cần tìm.

*Nhận xét.* Một số bạn tìm được $n = 3$ thỏa mãn bài toán nhưng không chứng minh các giá trị còn lại của $n$ không thỏa mãn nên lời giải không đầy đủ. Ba bạn đọc giải đúng: Phan Đại Hoàng (Nghệ An), Võ Hoàng Minh Khôi (Đồng Tháp), Trần Sĩ Phương (Thừa Thiên Huế).

*NHƯ HOÀNG*

## Bài tập đề nghị — Bài toán 87

*Mời bạn đọc gửi lời giải về Tòa soạn TH&TT trước ngày 30.11.2023.*

**BÀI TOÁN 87.** *Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng*

$$a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a) \ge 0.$$

*Xác định các trường hợp cho ta đẳng thức.*

*KHÁNH HỮU (Hà Nội)*
