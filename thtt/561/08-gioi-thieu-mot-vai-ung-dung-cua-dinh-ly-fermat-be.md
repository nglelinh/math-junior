---
layout: thtt_article
title: "Giới thiệu một vài ứng dụng của định lý Fermat bé"
slug: "08-gioi-thieu-mot-vai-ung-dung-cua-dinh-ly-fermat-be"
section: "Phương pháp giải toán"
author: "Trương Văn Cường (GV THCS Nguyễn Khuyến, Chư Sê, Gia Lai), Trần Thị Thanh Minh (GV THPT Nguyễn Bỉnh Khiêm, Gia Lai), Trần Minh Vũ (GV THPT Trần Cao Vân, Gia Lai)"
issue: 561
month: 3
year: 2024
magazine_pages: "31–38"
pages: "31–38"
lang: vi
permalink: /thtt/561/08-gioi-thieu-mot-vai-ung-dung-cua-dinh-ly-fermat-be/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/photos/fermat-portrait.webp' | relative_url }}" alt="Chân dung nhà toán học Pierre de Fermat (1601–1665)">
  <figcaption>Pierre de Fermat (1601–1665).</figcaption>
</figure>

Nhà toán học Pháp Pierre de Fermat nổi tiếng với cả định lý Fermat lớn ($x^n + y^n = z^n$ không có nghiệm nguyên dương với $n > 2$, được Andrew Wiles chứng minh sau gần 350 năm) và định lý Fermat bé — một trong những kết quả nền tảng của số học sơ cấp được ông nêu trong thư gửi Bessy năm 1640. Bài viết này giới thiệu một số ứng dụng của định lý Fermat bé trong bài toán chia hết, dãy số và phương trình nghiệm nguyên.

## 1. Định lý và các cách chứng minh

**Định lý 1.1 (Định lý Fermat bé).** *Cho $p$ là số nguyên tố, khi đó với mọi số nguyên $a$ không là bội của $p$ ta có:*
$$a^{p-1} \equiv 1 \pmod p. \quad (1.1)$$

- **Nhận xét 1:** Những hợp số $p$ thỏa mãn (1.1) với $a$ không chia hết cho $p$ gọi là số giả nguyên tố.
- **Nhận xét 2:** Từ (1.1) suy ra dạng tương đương đúng với mọi $a \in \mathbb{Z}$:
$$a^p \equiv a \pmod p. \quad (1.2)$$
- **Nhận xét 3:** Với $p$ nhỏ có thể kiểm chứng trực tiếp: $a^3 - a = a(a - 1)(a + 1) \vdots 3$, $a^5 - a = a(a^2 - 1)(a^2 + 1) \vdots 5$.

**Chứng minh 1 (Quy nạp theo $a$).** Cố định số nguyên tố lẻ $p$. Với $a = 1$, (1.2) hiển nhiên đúng. Giả sử $A_k = k^p - k \equiv 0 \pmod p$. Ta có:
$$A_{k+1} - A_k = (k + 1)^p - k^p - 1 = \sum_{l=1}^{p-1} C_p^l k^l.$$
Vì $p$ nguyên tố nên $C_p^l = \dfrac{p(p - 1)\cdots(p - l + 1)}{l!} \equiv 0 \pmod p$ với mọi $1 \le l \le p - 1$. Suy ra $A_{k+1} \equiv A_k \equiv 0 \pmod p$. Tương tự cho $k - 1$.

**Chứng minh 2 (Hệ thặng dư đầy đủ).** Với $p \nmid a$, tập $\{0, a, 2a, \dots, (p - 1)a\}$ là hệ thặng dư đầy đủ modulo $p$, do đó:
$$a \cdot 2a \cdots (p - 1)a \equiv 1 \cdot 2 \cdots (p - 1) \pmod p \Leftrightarrow a^{p-1}(p - 1)! \equiv (p - 1)! \pmod p.$$
Vì $\gcd((p - 1)!, p) = 1$, suy ra $a^{p-1} \equiv 1 \pmod p$.

**Hệ quả 1.2.** *Cho $n = p_1 p_2 \cdots p_k$ là tích các số nguyên tố phân biệt. Nếu $(p_j - 1) \mid (n - 1)$ với mọi $j \in \{1, \dots, k\}$ thì $a^n - a \equiv 0 \pmod n$ với mọi $a \in \mathbb{Z}$.*

## 2. Một vài ứng dụng của định lý Fermat bé

### 2.1. Bài toán chia hết

**Thí dụ 1.** *Chứng minh với mọi $a \in \mathbb{Z}$ ta có $a^3 + 5a \vdots 6$.*

*Lời giải.* Viết $a^3 + 5a = (a^3 - a) + 6a$. Theo định lý Fermat bé (hoặc tích $3$ số nguyên liên tiếp), $a^3 - a$ chia hết cho cả $2$ và $3$, nên chia hết cho $6$.

**Thí dụ 2.** *Chứng minh với mọi $a \in \mathbb{N}$ thì $a^5$ và $a$ có chữ số tận cùng giống nhau.*

*Lời giải.* Cần chứng minh $a^5 - a \equiv 0 \pmod{10}$. Theo Fermat bé $a^5 - a \equiv 0 \pmod 5$, và hiển nhiên $a^5 - a \equiv 0 \pmod 2$. Vì $\gcd(2, 5) = 1$ nên $a^5 - a \vdots 10$.

**Thí dụ 3.** *Tìm số dư khi chia $3^{2024}$ cho $43$.*

*Lời giải.* Vì $43$ nguyên tố và $2024 = 48 \cdot 42 + 8$, theo Fermat bé $3^{42} \equiv 1 \pmod{43}$, nên
$$3^{2024} \equiv 3^8 = 81^2 \equiv 38^2 \equiv 25 \pmod{43}.$$
Số dư cần tìm là $25$.

**Thí dụ 4.** *Tìm tất cả số nguyên tố $p$ sao cho $48^{p^2} + 1 \vdots p^2$.*

*Lời giải.* Rõ ràng $p \nmid 48$. Theo Fermat bé $48^p \equiv 48 \pmod p \Rightarrow 48^{p^2} \equiv 48^p \equiv 48 \pmod p$. Do $48^{p^2} \equiv -1 \pmod p$ nên $49 \equiv 0 \pmod p \Rightarrow p = 7$. Thử lại $p = 7$ thỏa mãn.

**Thí dụ 5 (TST Thừa Thiên Huế, 2021).** *Cho $p \in \mathbb{N}^*$, đặt $S(p) = \sum_{i=1}^{p} i^{2022}$.*
a) *Chứng minh $S(7)$ không chia hết cho $7$.*
b) *Tìm tất cả số nguyên tố $p < 2022$ sao cho $S(p)$ không chia hết cho $p$.*

*Lời giải.*
a) Vì $2022 \equiv 0 \pmod 6$, theo Fermat bé $i^{2022} \equiv 1 \pmod 7$ với $i = 1, \dots, 6$, nên $S(7) \equiv 6 \pmod 7$.
b) Với $p = 2$: $S(2) = 1^{2022} + 2^{2022} \equiv 1 \pmod 2$ (thỏa mãn). Với $p$ nguyên tố lẻ, viết $2022 = k(p - 1) + r$ ($0 \le r < p - 1$). Khi đó $S(p) \equiv \sum_{i=1}^{p-1} i^r \pmod p$.
- Nếu $r = 0$: $S(p) \equiv p - 1 \not\equiv 0 \pmod p$ (thỏa mãn).
- Nếu $0 < r < p - 1$: chọn $a$ là căn nguyên thủy modulo $p$, khi đó $S(p) \equiv \sum_{i=1}^{p-1} (a^r)^i = \dfrac{a^{rp} - a^r}{a^r - 1} \equiv 0 \pmod p$ vì $p \nmid (a^r - 1)$ và $a^{rp} \equiv a^r \pmod p$.

Vậy $(p - 1) \mid 2022 = 2 \cdot 3 \cdot 337$ với $p - 1$ chẵn, kiểm tra tính nguyên tố thu được $p \in \{2, 3, 7\}$.

### 2.2. Ứng dụng cho dãy số

**Thí dụ 6.** *Cho dãy Fibonacci $(F_n)$ với $F_1 = F_2 = 1, F_{n+2} = F_{n+1} + F_n$. Chứng minh với mọi số nguyên tố $p$ có dạng $5m \pm 1$ thì $F_{p-1} \equiv 0 \pmod p$.*

*Lời giải.* Từ công thức Binet:
$$2^{p-1} F_{p-1} = \frac{1}{\sqrt{5} }\left[(1 + \sqrt{5})^{p-1} - (1 - \sqrt{5})^{p-1}\right] = 2\sum_{i=0}^{(p-3)/2} C_{p-1}^{2i+1} 5^i.$$
Vì $C_p^k \equiv 0 \pmod p \Rightarrow C_{p-1}^{2i+1} \equiv -1 \pmod p$, suy ra:
$$2^{p-1} F_{p-1} \equiv -2\left(1 + 5 + \cdots + 5^{(p-3)/2}\right) = -2\cdot\frac{5^{(p-1)/2} - 1}{4} \pmod p.$$
Với $p \equiv \pm 1 \pmod 5$, $5$ là số chính phương modulo $p$ nên $5^{(p-1)/2} \equiv 1 \pmod p$, suy ra $F_{p-1} \equiv 0 \pmod p$.

**Thí dụ 7.** *Cho dãy $(u_n)$ với $u_0 = 1, u_1 = -1, u_{n+1} = 6u_n + 5u_{n-1}\ (n \ge 1)$. Chứng minh $u_{2012} \equiv 2010 \pmod{2011}$.*

*Lời giải.* Xét dãy phụ $v_0 = 1, v_1 = -1, v_{n+1} = 6v_n + 2016v_{n-1}$ sao cho $v_n \equiv u_n \pmod{2011}$. Phương trình đặc trưng $x^2 - 6x - 2016 = 0$ có hai nghiệm nguyên $x = 48$ và $x = -42$, nên:
$$v_n = \frac{41 \cdot 48^n + 49 \cdot (-42)^n}{90}.$$
Vì $2011$ nguyên tố và $\gcd(2011, 90) = 1$, theo Fermat bé ($48^{2010} \equiv (-42)^{2010} \equiv 1 \pmod{2011}$):
$$41 \cdot 48^{2012} + 49 \cdot (-42)^{2012} + 90 \equiv 41 \cdot 48^2 + 49 \cdot (-42)^2 + 90 = 180990 = 90 \cdot 2011 \equiv 0 \pmod{2011}.$$
Suy ra $u_{2012} \equiv v_{2012} \equiv -1 \equiv 2010 \pmod{2011}$.

**Thí dụ 8.** *Cho dãy $(u_n)$ với $u_1 = 5, u_2 = 11, u_{n+1} = 2u_n - 3u_{n-1}\ (n \ge 2)$. Chứng minh $u_{2002} \equiv 0 \pmod{11}$.*

*Lời giải.* Xét dãy phụ $v_1 = 5, v_2 = 11, v_{n+1} = 2v_n + 8v_{n-1}$ có $v_n \equiv u_n \pmod{11}$. Phương trình $x^2 - 2x - 8 = 0$ có nghiệm $x = -2, x = 4$, nên $v_n = \dfrac{7 \cdot 4^n - 6 \cdot (-2)^n}{8}$. Theo Fermat bé ($2002 = 200 \cdot 10 + 2$):
$$7 \cdot 4^{2002} - 6 \cdot (-2)^{2002} \equiv 7 \cdot 4^2 - 6 \cdot 2^2 = 88 \equiv 0 \pmod{11}.$$

### 2.3. Bài toán tìm nghiệm nguyên

**Bổ đề 2.3.1.** *Cho $p$ là số nguyên tố dạng $6k + 5$ ($k \in \mathbb{N}$). Nếu $x, y \in \mathbb{Z}$ thỏa mãn $x^3 + y^3 \equiv 0 \pmod p$ thì $x + y \equiv 0 \pmod p$.*

*Chứng minh.* Nếu $p \mid x$ thì $p \mid y$ nên $p \mid (x + y)$. Nếu $p \nmid x, p \nmid y$: theo Fermat bé $x^{6k+4} \equiv y^{6k+4} \pmod p$. Lại có $x^3 \equiv -y^3 \pmod p \Rightarrow x^{6k+3} \equiv -y^{6k+3} \pmod p \Rightarrow x^{6k+4} \equiv -xy^{6k+3} \pmod p$. Suy ra $y^{6k+3}(x + y) \equiv 0 \pmod p \Rightarrow x + y \equiv 0 \pmod p$.

**Hệ quả 2.3.2.** *Với $p = 6k + 5$ nguyên tố và $q$ nguyên tố thỏa mãn $2 < q < p$, phương trình $x^3 + y^3 = p(xy + q^2)$ trên $\mathbb{N}$ có nghiệm $(x, y) = \left(\dfrac{p - q}{2}, \dfrac{p + q}{2}\right)$ và hoán vị.*

**Thí dụ 9.** *Tìm tất cả nghiệm nguyên của phương trình $x^3 + y^3 = 3xy + 3$.*

*Lời giải.* Dễ thấy $3 \nmid x, 3 \nmid y$ và $x + y \equiv x^3 + y^3 \equiv 0 \pmod 3$. Đặt $x + y = 3k\ (k \in \mathbb{Z})$, phương trình trở thành $k(x^2 - xy + y^2) = xy + 1$.
- Nếu $\lvert k \rvert > 1$: $\lvert k \rvert(x^2 - xy + y^2) \ge 2\lvert xy \rvert$ — xét trực tiếp $k \in \{0, 1, -1\}$ thu được các nghiệm $(1, -1), (-1, 1), (1, 2), (2, 1)$.

**Thí dụ 10 (TST Thái Lan 2013).** *Tìm các số nguyên dương $x, y$ thỏa mãn $x^3 + y^3 = 4(x^2y + y^2x - 5)$.*

*Lời giải.* Dễ thấy $x, y$ lẻ nên $x + y$ chẵn, hơn nữa từ $x^3 + y^3 = (x + y)[(x + y)^2 - 3xy] \equiv 0 \pmod 4$ suy ra $4 \mid (x + y)$. Đặt $x + y = 4m\ (m \in \mathbb{N}^*)$, phương trình trở thành $m(x^2 + y^2 - 5xy) = -5$, suy ra $m \in \{1, 5\}$.
- $m = 1 \Rightarrow x + y = 4, xy = 3 \Rightarrow (x, y) \in \{(1, 3), (3, 1)\}$.
- $m = 5 \Rightarrow x + y = 20, xy = \dfrac{401}{7}$ (loại).

**Thí dụ 11.** *Tìm các nghiệm nguyên dương của $x^3 + y^3 = 911(xy + 49)$.*

*Lời giải.* Áp dụng Hệ quả 2.3.2 với $p = 911, q = 7$, ta được $(x, y) \in \{(459, 452), (452, 459)\}$.

**Thí dụ 12 (TST Thái Lan 2013 ngày 7).** *Tìm các số nguyên dương $x, y, z$ thỏa mãn $x^3(y^3 + z^3) = 2012(xyz + 2)$.*

*Lời giải.* Viết $x[x^2(y^3 + z^3) - 2012yz] = 2^3 \cdot 503$, nên $x$ chỉ có thể có ước nguyên tố là $2$ và $503$. Xét modulo $16$ và modulo $503^2$ loại trừ các bội $4$ và $503$, suy ra $x \in \{1, 2\}$.
- Vì $503 \equiv 5 \pmod 6$, theo Bổ đề 2.3.1 ta có $503 \mid (y + z)$, đặt $y + z = 503t\ (t \in \mathbb{N}^*)$.
- Với $x = 1$: $t(y - z)^2 + (t - 4)yz = 8 \Rightarrow 1 \le t \le 4$ và $t$ chẵn ($t \in \{2, 4\}$), cả hai trường hợp đều vô nghiệm nguyên.
- Với $x = 2$: $t(y - z)^2 + (t - 1)yz = 1 \Rightarrow t = 1 \Rightarrow y + z = 503, (y - z)^2 = 1$.

Vậy các bộ nghiệm là $(2, 252, 251)$ và $(2, 251, 252)$.

## 3. Bài tập tương tự

1. Tìm tất cả nghiệm nguyên của phương trình $x^3 + y^3 = 2013$.
2. Tìm nghiệm nguyên của phương trình $x^3 + y^3 = 2xy + 8$.
3. *(IMO 1997)* Chứng minh phương trình $x^3 + y^3 + z^3 = 2003$ không có nghiệm nguyên dương.
4. *(Thi HSG Quảng Bình, lớp 9, 2020)* Giải phương trình nghiệm nguyên dương $x^3 + y^3 = x^2 + y^2 + 42xy$.
5. *(Thi THPT chuyên Tin, Gia Lai, 2020)* Giải phương trình nghiệm nguyên dương $x^3(y^3 + z^3) = 2020(xyz + 2)$.
6. Giải phương trình nghiệm nguyên $x^3 + y^3 = 7(14xy + 3)$.
7. *(IMO Shortlist 2014)* Tìm số nguyên tố $p$ và các số nguyên dương $x, y$ thỏa mãn $x^{p-1} + y$ và $x + y^{p-1}$ đều là lũy thừa với số mũ nguyên dương của $p$.
8. Tìm số nguyên dương $a, b, n$ và số nguyên tố $p$ sao cho $a^{2013} + b^{2013} = p^n$.
9. Cho $p$ nguyên tố lẻ và $S_k = 1^k + 2^k + \cdots + (p - 1)^k$. Chứng minh $S_k \equiv p - 1 \pmod p$ nếu $(p - 1) \mid k$, và $S_k \equiv 0 \pmod p$ trong các trường hợp còn lại.
10. *(TST Lào Cai, vòng 1, 2021)* a) Cho $n > 1$ và $2^n + 1 \equiv 0 \pmod n$, chứng minh $3 \mid n$. b) Tìm $x, y \in \mathbb{N}^*$ thỏa mãn $3^x - 1 = y \cdot 2^x$.
11. *(TST Lào Cai, vòng 2, 2021)* Tìm các số nguyên tố $p, q$ sao cho $(5^p - 2^q)(5^q - 2^p) \equiv 0 \pmod{pq}$.
12. *(TST Phú Yên 2021)* Cho $a \in \mathbb{Z}$, chứng minh tồn tại hai ước nguyên tố $p, q$ của $a^{2021} - 1$ sao cho $2021 \mid (p - 1)(q - 1)$.

## Tài liệu tham khảo

1. Lê Thanh Hiền, *Ứng dụng của dãy số Fibonacci trong toán sơ cấp*, Luận văn thạc sĩ khoa học, 2015.
2. Trần Nam Dũng (Chủ biên), *Các phương pháp giải toán qua các kỳ thi Olympic*, Gặp gỡ Toán học – Vật lý, TP. Hồ Chí Minh, 2020.
3. Văn Phú Quốc, *Số học*, NXB Đại học Quốc gia Hà Nội, 2015.
4. Nicolai Vorobiev, *Fibonacci Numbers*, Springer Basel AG / Birkhäuser Verlag, 2002.
