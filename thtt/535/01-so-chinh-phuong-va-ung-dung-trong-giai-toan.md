---
layout: thtt_article
title: "Số chính phương và ứng dụng trong giải toán"
slug: "01-so-chinh-phuong-va-ung-dung-trong-giai-toan"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, Q. Hồng Bàng, Hải Phòng)"
issue: 535
month: 1
year: 2022
magazine_pages: "1–9"
pages: "1–9"
lang: vi
permalink: /thtt/535/01-so-chinh-phuong-va-ung-dung-trong-giai-toan/
---

Các bài toán về số chính phương học sinh được học từ năm lớp 6. Bài viết này đưa ra một số bài toán tìm số chính phương và một số ứng dụng. Để bắt đầu chúng ta nhắc lại một vài kiến thức cơ bản:

1. Số chính phương là bình phương của một số tự nhiên.
2. Số chính phương chỉ có thể tận cùng bằng $0, 1, 4, 5, 6, 9$; không thể có tận cùng bằng $2, 3, 7, 8$.
3. Cho $a$ là số chính phương, $a$ chia hết cho số nguyên tố $p$ thì $a \vdots p^2$.
4. Cho $a$ là số chính phương thì: $a$ chia cho $3$ có số dư là $0, 1$; $a$ chia cho $4$ có số dư là $0, 1$.
5. Không tìm được số chính phương $x$ nếu $a^2 < x < (a + 1)^2$, với $a \in \mathbb{Z}$.

## Dạng 1. Tìm các số chính phương

**Bài 1.1.** *Tìm tất cả các số chính phương gồm $4$ chữ số, biết rằng khi thêm $1$ đơn vị vào chữ số hàng nghìn, thêm $3$ đơn vị vào chữ số hàng trăm, thêm $5$ đơn vị vào chữ số hàng chục, thêm $3$ đơn vị vào chữ số hàng đơn vị, ta vẫn được một số chính phương.*

**Lời giải.** Gọi số cần tìm là $\overline{abcd}\ (a, b, c, d \in \mathbb{N};\, 0 \le a, b, c, d \le 9,\, a \ne 0)$.

Theo đề bài $\overline{abcd} = k^2$ và $\overline{(a + 1)(b + 3)(c + 5)(d + 3)} = m^2$, $(k, m \in \mathbb{N};\, 31 < k < m < 100)$.

Suy ra:
$$\overline{abcd} + 1353 = m^2 \Rightarrow k^2 + 1353 = m^2$$
$$\Leftrightarrow (m - k)(m + k) = 1353 = 1 \cdot 1353 = 3 \cdot 451 = 11 \cdot 123 = 33 \cdot 41.$$

Có $0 < m - k \le m + k$, ta có các trường hợp:

- $\begin{cases} m - k = 1 \\ m + k = 1353 \end{cases} \Leftrightarrow \begin{cases} m = 677 \\ k = 676 \end{cases}$ (loại).
- $\begin{cases} m - k = 3 \\ m + k = 451 \end{cases} \Leftrightarrow \begin{cases} m = 227 \\ k = 224 \end{cases}$ (loại).
- $\begin{cases} m - k = 11 \\ m + k = 123 \end{cases} \Leftrightarrow \begin{cases} m = 67 \\ k = 56 \end{cases}$ (chọn).
- $\begin{cases} m - k = 33 \\ m + k = 41 \end{cases} \Leftrightarrow \begin{cases} m = 37 \\ k = 4 \end{cases}$ (loại).

Vậy $\overline{abcd} = 56^2 = 3136$.

Từ bài toán trên xét bài toán tìm $2$ số chính phương mà các chữ số ở mỗi hàng tương ứng của hai số cùng hơn kém một số.

**Bài 1.2.** *Tìm hai số chính phương $A$ và $B$ có $4$ chữ số và các chữ số ở mỗi hàng tương ứng của $A$ và $B$ cùng hơn kém một số.*

**Lời giải.** Đặt là: $A = \overline{a_1 a_2 a_3 a_4} = p^2$, $B = \overline{b_1 b_2 b_3 b_4} = q^2$ $(31 < p, q < 100)$. Giả sử $A > B$ và $a_i - b_i = x$, với $i \in \{1; 2; 3; 4\},\, x \in \{1; 2; 3; \dots; 8\}$. Ta có:
$$A - B = p^2 - q^2 = (p - q)(p + q) = \overline{xxxx} \quad (1).$$

Suy ra: $(p - q)(p + q) = 1111 \cdot x = 11 \cdot 101x\ (1)$.

Do đó $(p - q)(p + q) \vdots 101$, mà $0 < p - q < 69$, $p + q < 200$, suy ra $p + q = 101$. Thay vào $(1)$ suy ra: $p - q = 11 \cdot x \Rightarrow p - q \in \{11; 22; 33; 44; 55; 66\}$.

Mà $(p - q), (p + q)$ cùng tính chẵn lẻ, $p + q = 101$ nên $p - q \in \{11; 33; 55\}$. Ta có các trường hợp:

- $\begin{cases} p - q = 11 \\ p + q = 101 \end{cases} \Rightarrow \begin{cases} p = 56 \\ q = 45 \end{cases} \Rightarrow \begin{cases} A = 56^2 \\ B = 45^2 \end{cases} \Rightarrow \begin{cases} A = 3136 \\ B = 2025 \end{cases}$ (thỏa mãn).
- $\begin{cases} p - q = 33 \\ p + q = 101 \end{cases} \Rightarrow \begin{cases} p = 67 \\ q = 34 \end{cases} \Rightarrow \begin{cases} A = 67^2 \\ B = 34^2 \end{cases} \Rightarrow \begin{cases} A = 4489 \\ B = 1156 \end{cases}$ (thỏa mãn).
- $\begin{cases} p - q = 55 \\ p + q = 101 \end{cases} \Rightarrow \begin{cases} p = 78 \\ q = 23 \end{cases}$ (loại).

Vậy $\begin{cases} A = 3136 \\ B = 2025 \end{cases};\, \begin{cases} A = 4489 \\ B = 1156 \end{cases}$.

**Bài 1.3.** *Cho $\overline{abcd}$ và $\overline{dcba}$ là các số chính phương có $4$ chữ số khác nhau, sao cho $\overline{dcba}$ chia hết cho $\overline{abcd}$. Tìm số $\overline{abcd}$.*

**Lời giải.** Đặt $\overline{abcd} = m^2\ (m \in \mathbb{N},\, 31 < m < 100)$.

Do $\overline{dcba} \vdots \overline{abcd}$ nên $\overline{dcba} = m^2 t$, với $1 < t \le 9$.

Mà $\overline{dcba}$ là số chính phương. Suy ra $t$ là số chính phương. Đặt $t = n^2,\, 1 < n^2 \le 9 \Rightarrow n \in \{2; 3\}$. Do đó:
$$\overline{dcba} = m^2 n^2 = (mn)^2,\quad 32 \le mn \le 99.$$

Do $n \ge 2$, nên $m < 50$. Ta có:
$$\overline{dcba} - \overline{abcd} = 999d + 90c - 90b - 999a.$$

Suy ra: $(\overline{dcba} - \overline{abcd}) \vdots 9 \Rightarrow \overline{dcba} - \overline{abcd} = m^2 n^2 - m^2 = m^2(n^2 - 1) \vdots 9$. Do $n \in \{2; 3\} \Rightarrow m \vdots 3$. Lại có:
$$(\overline{dcba} + \overline{abcd}) \vdots 11 \Rightarrow \overline{dcba} + \overline{abcd} = m^2(n^2 + 1) \vdots 11 \Rightarrow m \vdots 11.$$

Vậy $m \vdots 3,\, m \vdots 11,\, m < 50$, suy ra $m = 33$. Do đó $\overline{abcd} = 33^2 = 1089$, $\overline{dcba} = 9801 = 99^2$ (thỏa mãn). Vậy số $\overline{abcd} = 1089$.

**Bài 1.4.** *Tìm số có $4$ chữ số $\overline{abcd}$ biết $\overline{abd}$ là số chính phương và nếu cộng thêm $72$ vào số $\overline{abcd}$ thì được một số chính phương.*

**Lời giải.** Ta có một số chính phương có tận cùng là: $0; 1; 4; 5; 6; 9$. Do $\overline{abd}$ là số chính phương nên $d \in \{0; 1; 4; 5; 6; 9\}\ (1)$. Do $\overline{abcd} + 72$ là số chính phương nên
$$d + 2 \in \{0; 1; 4; 5; 6; 9\} \Leftrightarrow d \in \{8; 9; 2; 3; 4; 7\} \quad (2).$$

Từ $(1)$ và $(2)$ suy ra $d \in \{4; 9\}$.

- **TH1:** $d = 4 \Rightarrow \overline{ab4} = y^2;\, \overline{abc4} + 72 = \overline{abc6} + 70 = x^2$. Ta có $y^2$ có tận cùng $4$, suy ra $y$ có tận cùng là: $2; 8$. Ta có $x^2$ có tận cùng $6$, suy ra $x$ có tận cùng là: $4; 6$. Từ $\overline{ab4} = y^2 \Rightarrow 100 < y^2 < 1000 \Rightarrow 10 < y \le 31$. Do đó $y \in \{12; 18; 22; 28\}$.
  - Nếu $y = 12 \Rightarrow y^2 = 144 \Rightarrow x^2 = \overline{14c6} + 70 \Rightarrow 1400 < x^2 < 1600 \Rightarrow 37 < x < 40$ (không thỏa mãn $x$ có tận cùng là $4; 6$).
  - Nếu $y = 18 \Rightarrow y^2 = 324 \Rightarrow x^2 = \overline{32c6} + 70 \Rightarrow 3200 < x^2 < 3400 \Rightarrow 56 < x < 59$ (không thỏa mãn $x$ có tận cùng là $4; 6$).
  - Nếu $y = 22 \Rightarrow y^2 = 484 \Rightarrow x^2 = \overline{48c6} + 70 \Rightarrow 4800 < x^2 < 5000 \Rightarrow 69 < x < 71$ (không thỏa mãn $x$ có tận cùng là $4; 6$).
  - Nếu $y = 28 \Rightarrow y^2 = 784 \Rightarrow x^2 = \overline{78c6} + 70 \Rightarrow 7800 < x^2 < 8000 \Rightarrow 88 < x < 90$ (không thỏa mãn $x$ có tận cùng là $4; 6$).
- **TH2:** $d = 9 \Rightarrow \overline{ab9} = y^2;\, \overline{abc9} + 72 = \overline{abc1} + 80 = x^2$. Suy ra $y$ có tận cùng là: $3; 7$. Số $x$ có tận cùng là: $1; 9$. Từ $\overline{ab9} = y^2 \Rightarrow 100 < y^2 < 1000 \Rightarrow 10 < y \le 31$. Do đó $y \in \{13; 17; 23; 27\}$.
  - Nếu $y = 13 \Rightarrow y^2 = 169$ và $x^2 = \overline{16c1} + 80 \Rightarrow 1600 < x^2 < 1800 \Rightarrow 40 < x < 43$. Khi đó $x = 41$, suy ra $\overline{abcd} = 1609$ (thỏa mãn).
  - Nếu $y = 17 \Rightarrow y^2 = 289$ và $x^2 = \overline{28c1} + 80 \Rightarrow 2800 < x^2 < 3000 \Rightarrow 52 < x < 55$ (không thỏa mãn).
  - Nếu $y = 23 \Rightarrow y^2 = 529$ và $x^2 = \overline{52c1} + 80 \Rightarrow 5200 < x^2 < 5400 \Rightarrow 72 < x < 74$ (không thỏa mãn).
  - Nếu $y = 27 \Rightarrow y^2 = 729$ và $x^2 = \overline{72c1} + 80 \Rightarrow 7200 < x^2 < 7400 \Rightarrow 84 < x < 87$ (không thỏa mãn).

Vậy số cần tìm là $\overline{abcd} = 1609$.

**Bài 1.5.** *Tìm số $A = \overline{a_1 a_2 a_3 b_1 b_2 b_3 a_1 a_2 a_3}$, $(a_1 \ne 0)$ và $\overline{b_1 b_2 b_3} = 2 \cdot \overline{a_1 a_2 a_3}$ đồng thời $A$ viết dưới dạng $p_1^2 p_2^2 p_3^2 p_4^2$ với $p_1, p_2, p_3, p_4$ là $4$ số nguyên tố khác nhau.*

**Lời giải.** Số
$$A = \overline{a_1 a_2 a_3} \cdot 10^6 + \overline{b_1 b_2 b_3} \cdot 10^3 + \overline{a_1 a_2 a_3} = \overline{a_1 a_2 a_3} \cdot 10^6 + 2 \cdot \overline{a_1 a_2 a_3} \cdot 10^3 + \overline{a_1 a_2 a_3}$$
$$= \overline{a_1 a_2 a_3} \cdot (10^6 + 2 \cdot 10^3 + 1) = \overline{a_1 a_2 a_3} \cdot (10^3 + 1)^2 = \overline{a_1 a_2 a_3} \cdot 7^2 \cdot 11^2 \cdot 13^2.$$

Từ $200 \le 2 \cdot \overline{a_1 a_2 a_3} = \overline{b_1 b_2 b_3} < 1000 \Rightarrow 100 \le \overline{a_1 a_2 a_3} < 500$. Ta có $7; 11; 13$ là ba số nguyên tố khác nhau. Theo đề bài suy ra $\overline{a_1 a_2 a_3} = p^2$, với $p$ là số nguyên tố khác với $7; 11; 13$. Ta có: $100 \le \overline{a_1 a_2 a_3} = p^2 < 500 \Rightarrow 10 < p < 23$. Do đó $p \in \{17; 19\}$.

- **TH1:** $p = 17 \Rightarrow \overline{a_1 a_2 a_3} = 17^2 = 289 \Rightarrow \overline{b_1 b_2 b_3} = 578$.
- **TH2:** $p = 19 \Rightarrow \overline{a_1 a_2 a_3} = 19^2 = 361 \Rightarrow \overline{b_1 b_2 b_3} = 722$.

Vậy $A \in \{289578289;\, 361722361\}$.

**Bài 1.6.** *Tìm số tự nhiên $A$ biết rằng $3$ mệnh đề sau có $2$ mệnh đề đúng, $1$ mệnh đề sai:*
1) *$A + 51$ là số chính phương.*
2) *Chữ số tận cùng về bên phải số $A$ là chữ số $1$.*
3) *$A - 38$ là số chính phương.*

**Lời giải.** Nếu mệnh đề 2) đúng thì $A + 51$ có tận cùng là $2$. Suy ra $A + 51$ không là số chính phương. Từ mệnh đề 2) đúng thì $A - 38$ có tận cùng là $3$. Do đó $A - 38$ không là số chính phương. Vậy nếu mệnh đề 2) đúng thì mệnh đề 1) và 3) là sai (trái với giả thiết).

Do đó mệnh đề 2) sai, mệnh đề 1) và 3) đúng.

Đặt $A + 51 = m^2,\, A - 38 = n^2$, với $m, n \in \mathbb{Z}^+,\, m > n$.

Suy ra: $m^2 - n^2 = 89 \Leftrightarrow (m + n)(m - n) = 89$.

Ta có: $m + n > m - n,\, (m + n, m - n \in \mathbb{Z}^+)$ và $89$ là số nguyên tố nên
$$\begin{cases} m + n = 89 \\ m - n = 1 \end{cases} \Leftrightarrow \begin{cases} m = 45 \\ n = 44 \end{cases}.$$

Do đó $A + 51 = 45^2 \Leftrightarrow A = 1974$.

**Bài 1.7.** *Tìm tất cả các số tự nhiên khác $0$ mà $3$ lần số đó bằng bình phương của tổng các chữ số của nó.*

**Lời giải.** Đặt $N = \overline{abc \dots xyz}$ ($n$ chữ số), $(0 \le a, b, c, \dots, x, y, z \le 9;\, a \ne 0)$.

Ta có $3N = (a + b + c + \dots + x + y + z)^2$. Ta có:
$$a + b + c + \dots + x + y + z \le 9n \Rightarrow 3N \le (9n)^2 \Leftrightarrow N \le 27n^2 \quad (*).$$

Nếu $n \ge 4 \Rightarrow 27n^2 \ge 27 \cdot 4^2 = 432$, mà $N \ge 1000$, không thỏa mãn $(*)$. Suy ra $n \le 3$.

- **TH1:** $n = 1$ thì $3a = a^2 \Rightarrow a = 3$. Suy ra $N = 3$.
- **TH2:** $n = 2$ thì $3\overline{ab} = (a + b)^2 \Rightarrow (a + b) \vdots 3$. Đặt $a + b = 3m \Rightarrow 3\overline{ab} = 9m^2 \Leftrightarrow \overline{ab} = 3m^2$. Ta có:
  $$(10a + b) - (a + b) = 3m^2 - 3m \Rightarrow 9a = 3m(m - 1) \Rightarrow 3a = m(m - 1) \Rightarrow a \text{ là số chẵn.}$$
  Ta nhận thấy $m \le 5$ và $m \vdots 3$ hoặc $(m - 1) \vdots 3$.
  - Nếu $m \vdots 3 \Rightarrow m = 3$. Suy ra $\overline{ab} = 27$.
  - Nếu $(m - 1) \vdots 3 \Rightarrow m = 4$. Suy ra $\overline{ab} = 48$.
- **TH3:** $n = 3$ thì $3\overline{abc} = (a + b + c)^2 \Rightarrow (a + b + c) \vdots 3$. Đặt $a + b + c = 3m$. Vì $a + b + c \le 27 \Rightarrow 3\overline{abc} \le 27^2 \Leftrightarrow \overline{abc} \le 243 \Rightarrow a \in \{1; 2\}$.
  - Nếu $a = 1 \Rightarrow 1 + b + c = 3m\ (1)$, $\overline{1bc} = 3m^2\ (2)$. Từ $(1)$ suy ra: $3m \le 19 \Leftrightarrow m \le 6$. Từ $(2) \Rightarrow 3m^2 \ge 100 \Leftrightarrow m \ge 6$. Do đó $m = 6$. Suy ra $\overline{1bc} = 3 \cdot 6^2 = 108$. Khi đó $b = 0,\, c = 8$ nên $a + b + c = 1 + 0 + 8 = 9 < 3 \cdot 6$ (loại).
  - Nếu $a = 2 \Rightarrow 2 + b + c = 3m \Rightarrow \overline{2bc} = 3m^2 \Rightarrow 3m^2 \ge 200 \Rightarrow m \ge 9$ (loại).

Vậy các số cần tìm là: $3; 27; 48$.

*Nhận xét.* Để giải bài toán trước tiên ta khẳng định số cần tìm chỉ có nhiều nhất là $3$ chữ số, từ đó xét các trường hợp để giải.

**Bài 1.8.** *Tìm $4$ số tự nhiên có tính chất: Bình phương của mỗi số trong chúng cộng với ba số còn lại là số chính phương.*

**Lời giải.** Gọi bốn số tự nhiên cần tìm là $a, b, c, d$ với $a \ge b \ge c \ge d$. Ta có: $x = a^2 + b + c + d$, $y = a + b^2 + c + d$, $z = a + b + c^2 + d$, $t = a + b + c + d^2$ là các số chính phương.

Suy ra: $a^2 < x \le a^2 + 3a < (a + 2)^2 \Rightarrow x = (a + 1)^2$. Do đó: $x = (a + 1)^2 = a^2 + b + c + d$
$$\Rightarrow a = \frac{1}{2}(b + c + d - 1) < \frac{3b}{2} \quad (1).$$

Vậy: $b^2 < y < \dfrac{3b}{2} + b^2 + 2b < (b + 2)^2 \Rightarrow y = (b + 1)^2$.

Suy ra: $y = (b + 1)^2 = a + b^2 + c + d \Rightarrow b = \dfrac{1}{2}(a + c + d - 1)\ (2)$.

Từ $(1)$ và $(2)$ suy ra $a = b = c + d - 1\ (3)$.

- **TH1:** $d = 1 \Rightarrow a = b = c,\, z = (a + 1)^2$. Suy ra $t = 3a + 1$ là số chính phương, thì $t = 3a + 1 = (3k \pm 1)^2$. Suy ra:
  $$a = b = c = 3k^2 \pm 2k,\quad k \in \mathbb{N}.$$
- **TH2:** $d > 1$. Ta có: $c \le a < 2c$ (do $a = b = c + d - 1 < 2c$). Lại có $(c + 1)^2 = c^2 + 2c + 1 < z < c^2 + 2c + 2c + c < (c + 3)^2$, suy ra: $z = (c + 2)^2 = c^2 + 4c + 4 = a + b + c^2 + d \Leftrightarrow 2a + d = 4c + 4$. Kết hợp với $(3)$ ta có:
  $$\begin{cases} a = c + d - 1 \\ 2a + d = 4c + 4 \end{cases} \Leftrightarrow \begin{cases} a = c + d - 1 \\ 2(c + d - 1) + d = 4c + 4 \end{cases}$$
  $$\Rightarrow a = \frac{5d}{2} - 4,\quad c = \frac{3d}{2} - 3.$$
  Do $a, c \in \mathbb{N} \Rightarrow d = 2p \Rightarrow a = 5p - 4,\, c = 3p - 3$. Do $a \ge c \ge d \Rightarrow 5p - 4 \ge 3p - 3 \ge d = 2p \Rightarrow p \ge 3$. Ta có:
  $$z = 2a + c + d^2 = 2(5p - 4) + 3p - 3 + 4p^2 = 4p^2 + 13p - 11 \ge (2p + 2)^2.$$
  Lại có $4p^2 + 13p - 11 < (2p + 4)^2$. Do đó $(2p + 2)^2 \le z < (2p + 4)^2$. Ta có các trường hợp:
  - Với $z = 4p^2 + 13p - 11 = (2p + 2)^2 \Rightarrow p = 3$. Khi đó $a = b = 11,\, c = d = 6$.
  - Với $z = 4p^2 + 13p - 11 = (2p + 3)^2 \Rightarrow p = 20$. Khi đó $a = b = 96,\, c = 57,\, d = 40$.

*Kết luận:* Các bộ $(a, b, c, d)$ cần tìm là: $(3k^2 + 2k; 3k^2 + 2k; 3k^2 + 2k; 1)$; $(3k^2 - 2k; 3k^2 - 2k; 3k^2 - 2k; 1)$; $(11; 11; 6; 6)$; $(96; 96; 57; 40)$ và các hoán vị của nó $(k \in \mathbb{N})$.

*Nhận xét.* Bài toán trên là bài toán khó, do vai trò của $4$ số chính phương như nhau nên ta có thể giả thiết $4$ số đó sắp xếp được theo thứ tự. Từ đó ta xét các trường hợp của $d$. Trong lời giải bài toán ta đã sử dụng tính chất của số chính phương là: Nếu $x$ là số chính phương mà $n^2 < x < (n + 2)^2,\, n \in \mathbb{N}$ thì $x = (n + 1)^2$.

**Bài 1.9.** *Tìm $11$ số tự nhiên liên tiếp có tổng các bình phương của chúng là một số chính phương nhỏ hơn $10000$.*

**Lời giải.** Gọi $11$ số tự nhiên liên tiếp là: $n - 5, n - 4, n - 3, n - 2, n - 1, n, n + 1, n + 2, n + 3, n + 4, n + 5$ $(n \in \mathbb{N},\, n \ge 5)$. Ta có:
$$S = (n - 5)^2 + (n - 4)^2 + (n - 3)^2 + (n - 2)^2 + (n - 1)^2 + n^2 + (n + 1)^2 + (n + 2)^2 + (n + 3)^2 + (n + 4)^2 + (n + 5)^2 = 11(n^2 + 10).$$

Ta có: $S < 10000 \Rightarrow 11(n^2 + 10) < 10000 \Rightarrow n^2 < \dfrac{10000}{11} - 10 \Rightarrow n \le 29$.

$S$ là số chính phương $\Leftrightarrow n^2 + 10 = 11q^2\ (q \in \mathbb{N}^*)$. Suy ra: $q^2 = (n^2 + 10) : 11\ (*)$.

Ta có: $n^2 + 10 = n^2 - 1 + 11 \vdots 11 \Leftrightarrow (n - 1)(n + 1) \vdots 11$. Do đó $(n - 1) \vdots 11$ hoặc $(n + 1) \vdots 11$. Suy ra $n = 11k + 1$ hoặc $n = 11t - 1$, $(k, t \in \mathbb{N}^*)$.

- **TH1:** $n = 11k + 1,\, n \le 29$. Suy ra $n \in \{12; 23\}$.
  - Thay $n = 12$ vào $(*)$ không thỏa mãn.
  - Thay $n = 23$ vào $(*)$ tìm được $q = 7$. Suy ra: $S = 5929 = 77^2 < 10000$.
- **TH2:** $n = 11t - 1,\, n \le 29$. Suy ra $n \in \{10; 21\}$. Thay $n = 10; n = 21$ vào $(*)$ không thỏa mãn.

Vậy $n = 23$, tìm được $11$ số tự nhiên liên tiếp là: $18; 19; 20; \dots; 28$.

*Nhận xét.* Trong bài toán này ta đã đặt $11$ số tự nhiên liên tiếp một cách phù hợp, giới hạn giá trị cần tìm, từ đó xét các trường hợp để giải bài toán.

## Dạng 2. Chứng minh một số là số chính phương hoặc không là số chính phương

**Bài 2.1.** *Chứng minh rằng với số nguyên dương $n \ge 6$ thì số $a_n = 1 + \dfrac{2 \cdot 6 \cdot 10 \cdots (4n - 2)}{(n + 5)(n + 6)(n + 7) \cdots (2n)}$ là một số chính phương.*

**Lời giải.** Ta có:
$$a_n = 1 + \frac{2^n \cdot [1 \cdot 3 \cdot 5 \cdots (2n - 1)]}{(n + 5)(n + 6)(n + 7) \cdots (2n)} = 1 + \frac{2^n \cdot (2n)!}{[2 \cdot 4 \cdot 6 \cdots (2n)](n + 5)(n + 6)(n + 7) \cdots (2n)}$$
$$= 1 + \frac{(2n)!}{n!(n + 5)(n + 6)(n + 7) \cdots (2n)} = 1 + (n + 1)(n + 2)(n + 3)(n + 4)$$
$$= 1 + (n^2 + 5n + 4)(n^2 + 5n + 6) = (n^2 + 5n + 5)^2.$$

Vậy $a_n$ là số chính phương.

**Bài 2.2.** *Cho $a, b, c, d$ nguyên dương đôi một khác nhau và thỏa mãn*
$$\frac{2a + b}{a + b} + \frac{2b + c}{b + c} + \frac{2c + d}{c + d} + \frac{2d + a}{d + a} = 6.$$
*Chứng minh rằng $A = abcd$ là số chính phương.*

**Lời giải.** Ta có:
$$\frac{2a + b}{a + b} + \frac{2b + c}{b + c} + \frac{2c + d}{c + d} + \frac{2d + a}{d + a} = 6 \Leftrightarrow \frac{a}{a + b} + \frac{b}{b + c} + \frac{c}{c + d} + \frac{d}{d + a} = 2$$
$$\Leftrightarrow 1 - \frac{a}{a + b} - \frac{b}{b + c} + 1 - \frac{c}{c + d} - \frac{d}{d + a} = 0 \Leftrightarrow \frac{b}{a + b} - \frac{b}{b + c} + \frac{d}{c + d} - \frac{d}{d + a} = 0$$
$$\Leftrightarrow \frac{b(c - a)}{(a + b)(b + c)} + \frac{d(a - c)}{(c + d)(d + a)} = 0 \Leftrightarrow b(c + d)(d + a) - d(a + b)(b + c) = 0$$
$$\Leftrightarrow abc - acd + bd^2 - b^2 d = 0 \Leftrightarrow (b - d)(ac - bd) = 0 \Leftrightarrow ac - bd = 0 \Leftrightarrow ac = bd.$$

Vậy $A = abcd = (ac)^2$ là số chính phương.

**Bài 2.3.** *Cho $a, b, c$ là ba số phân biệt. Chứng minh rằng giá trị của biểu thức sau là số chính phương*
$$P(x) = \frac{(x - a)(x - b)}{(c - a)(c - b)} + \frac{(x - b)(x - c)}{(a - b)(a - c)} + \frac{(x - c)(x - a)}{(b - c)(b - a)}.$$

**Lời giải.**

*Cách 1.*
$$P(x) = \frac{x^2 - (a + b)x + ab}{(c - a)(c - b)} + \frac{x^2 - (b + c)x + bc}{(a - b)(a - c)} + \frac{x^2 - (c + a)x + ca}{(b - c)(b - a)} = Ax^2 - Bx + C$$
với
$$A = \frac{1}{(c - a)(c - b)} + \frac{1}{(a - b)(a - c)} + \frac{1}{(b - c)(b - a)} = 0;$$
$$B = \frac{a + b}{(c - a)(c - b)} + \frac{b + c}{(a - b)(a - c)} + \frac{c + a}{(b - c)(b - a)} = \frac{b^2 - a^2 + c^2 - b^2 + a^2 - c^2}{(a - b)(b - c)(c - a)} = 0;$$
$$C = \frac{ab}{(c - a)(c - b)} + \frac{bc}{(a - b)(a - c)} + \frac{ca}{(b - c)(b - a)} = \frac{-ab(a - b) - bc(b - c) - ca(c - a)}{(a - b)(b - c)(c - a)} = 1.$$

Vậy $P(x) = 1 = 1^2$ với mọi $x$. Do đó $P(x)$ có giá trị là số chính phương.

*Cách 2.* Xét đa thức
$$f(x) = \frac{(x - a)(x - b)}{(c - a)(c - b)} + \frac{(x - b)(x - c)}{(a - b)(a - c)} + \frac{(x - c)(x - a)}{(b - c)(b - a)} - 1.$$

Ta có $f(a) = f(b) = f(c) = 0$, do đó $f(x)$ có ba nghiệm phân biệt $a, b, c$ ($a, b, c$ đôi một khác nhau). Nhưng $f(x)$ là đa thức bậc $2$ nên $f(x)$ phải là đa thức $0$. Do đó: $f(x) = 0 \Rightarrow P(x) = 1,\, \forall x$. Vậy $P(x)$ có giá trị là số chính phương.

*Nhận xét.* Trong cách giải 2, ta đã sử dụng tính chất nghiệm của đa thức: Một đa thức bậc $n$ thì có không quá $n$ nghiệm (kể cả nghiệm bội). Do đó nếu đa thức bậc $n$ có $n + 1$ nghiệm thì đa thức đó là đa thức $0$.

**Bài 2.4.** *Cho hai số nguyên $a, b$ thỏa mãn $a^2 + b^2 + 1 = 2(ab + a + b)$. Chứng minh rằng $a$ và $b$ là hai số chính phương liên tiếp.*

**Lời giải.** Ta có:
$$a^2 + b^2 + 1 = 2(ab + a + b) \Leftrightarrow a^2 + b^2 + 1 - 2ab - 2a + 2b = 4b \Leftrightarrow (b - a + 1)^2 = 4b.$$

Suy ra: $(b - a + 1)^2 \vdots 4 \Rightarrow (b - a + 1) \vdots 2 \Rightarrow \dfrac{b - a + 1}{2}$ là số nguyên. Do đó $b = \left(\dfrac{b - a + 1}{2}\right)^2$ là số chính phương. Chứng minh tương tự có $a = \left(\dfrac{a - b + 1}{2}\right)^2 = \left(\dfrac{b - a - 1}{2}\right)^2$ cũng là số chính phương. Lại có $\dfrac{b - a + 1}{2} - \dfrac{b - a - 1}{2} = 1$. Suy ra $a$ và $b$ là hai số chính phương liên tiếp.

**Bài 2.5.** *Cho $a, b, c$ là các số nguyên tố cùng nhau thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} = \dfrac{1}{c}$. Chứng minh rằng các số $a + b$ và $abc$ đồng thời là các số chính phương.*

**Lời giải.** Từ giả thiết suy ra: $c(a + b) = ab \Leftrightarrow ab - ac - bc + c^2 = c^2 \Leftrightarrow (a - c)(b - c) = c^2\ (1)$.

Từ giả thiết suy ra $a > c,\, b > c$ nên $a - c > 0,\, b - c > 0$. Đặt $\text{ƯCLN}(a - c, b - c) = d$. Giả sử $d > 1$. Suy ra: $a - c \vdots d,\, b - c \vdots d \Rightarrow (a - c)(b - c) \vdots d^2$.

Từ $(1)$ suy ra: $c^2 \vdots d^2 \Rightarrow c \vdots d$, do đó $a$ và $b$ cùng chia hết cho $d$. Điều này trái với đề bài. Vậy $d = 1$, do đó hai số $a - c, b - c$ là hai số nguyên tố cùng nhau, nên từ $(1)$ suy ra $a - c, b - c$ là hai số chính phương.

Đặt $a - c = k^2,\, b - c = m^2,\, (k, m \in \mathbb{N}^*)$. Từ $(1)$ suy ra $c^2 = k^2 m^2 \Leftrightarrow c = km$. Do đó:
$$a + b = (a - c) + (b - c) + 2c = k^2 + m^2 + 2km = (k + m)^2$$
là số chính phương. Suy ra $abc = c^2(a + b) = c^2(k + m)^2$ là số chính phương.

*Nhận xét.* Lời giải bài toán đã dựa vào tính chất: Nếu $a$ và $b$ là hai số nguyên tố cùng nhau mà $ab = m^2,\, m \in \mathbb{N}$ thì $a, b$ đều là số chính phương.

**Bài 2.6.** *Với bộ $3$ số $(2; 5; 13)$ có tính chất: Tích hai số bất kỳ trừ $1$ là số chính phương. Chứng minh rằng không tồn tại số nguyên dương $d$ để bộ $4$ số $(2; 5; 13; d)$ có tính chất trên.*

**Lời giải.** Vì $2 \cdot 5 - 1 = 3^2,\, 2 \cdot 13 - 1 = 5^2,\, 5 \cdot 13 - 1 = 8^2$, ta khẳng định không tìm được số nguyên dương $d$ sao cho các số
$$x = 2d - 1,\quad y = 5d - 1,\quad z = 13d - 1$$
đều là số chính phương. Xét các trường hợp:

- **TH1:** $d \equiv 0, 2 \pmod{4} \Rightarrow x = 2d - 1 \equiv 3 \pmod{4}$, suy ra $x$ không là số chính phương.
- **TH2:** $d \equiv 3 \pmod{4} \Rightarrow y = 5d - 1 \equiv 2 \pmod{4}$, suy ra $y$ không là số chính phương.
- **TH3:** $d \equiv 1 \pmod{4} \Rightarrow d = 4k + 1 \Rightarrow x = 8k + 1,\, y = 4(5k + 1),\, z = 4(13k + 3),\, k \in \mathbb{N}$. Giả sử $x, y, z$ đều là số chính phương. Suy ra $8k + 1;\, 5k + 1;\, 13k + 3$ đều là số chính phương. Đặt $a^2 = 8k + 1,\, b^2 = 5k + 1,\, c^2 = 13k + 3$, $(a, b, c \in \mathbb{N}^*)$. Suy ra: $a^2 + b^2 = c^2 - 1$. Ta có: $c^2 - 1 \equiv 0, 3 \pmod{4}$, mà $a^2 + b^2 \equiv 0, 1, 2 \pmod{4}$, suy ra $a^2 + b^2 \equiv 0 \pmod{4} \Rightarrow a^2 \equiv b^2 \equiv 0 \pmod{4}$. Vậy $a$ là số chẵn. Mà $a^2 = 8k + 1$, nên $a$ là số lẻ (vô lí). Vậy không tồn tại số $d$.

*Nhận xét.* Lời giải đã sử dụng phương pháp chứng minh phản chứng và tính chất: Nếu $a^2 + b^2 \equiv 0 \pmod{4}$ thì $a^2 \equiv b^2 \equiv 0 \pmod{4}$.

**Bài 2.7.** *Cho $5$ số nguyên dương đôi một khác nhau sao cho mỗi số trong chúng không có ước số nguyên tố nào khác $2$ và $5$. Chứng minh rằng trong $5$ số đó tồn tại hai số mà tích của chúng là một số chính phương.*

**Lời giải.** Gọi các số đã cho là $a_i\ (i = \overline{1, 5})$. Biểu diễn $a_i = 2^{\alpha_i} \cdot 5^{\beta_i}$, với $\alpha_i, \beta_i \in \mathbb{N}$.

Xét năm cặp số $(\alpha_i, \beta_i),\, (i = \overline{1, 5})$, mỗi cặp sẽ rơi vào một trong các trường hợp: (chẵn, chẵn), (chẵn, lẻ), (lẻ, chẵn), (lẻ, lẻ). Theo nguyên lý Dirichlet, tồn tại hai cặp $(\alpha_i, \beta_i), (\alpha_j, \beta_j)$ cùng thuộc một trường hợp. Khi đó $\alpha_i + \alpha_j,\, \beta_i + \beta_j$ là những số chẵn $(i, j \in \{1, 2, \dots, 5\},\, i \ne j)$. Do đó:
$$a_i \cdot a_j = 2^{\alpha_i} \cdot 5^{\beta_i} \cdot 2^{\alpha_j} \cdot 5^{\beta_j} = 2^{\alpha_i + \alpha_j} \cdot 5^{\beta_i + \beta_j}$$
là số chính phương.

## Dạng 3. Tìm giá trị của biến để các biểu thức là số chính phương. Từ các số chính phương có các tính chất của các biến

**Bài 3.1.**
a) *Tìm tất cả các số nguyên dương $n$ sao cho: $M = 2^n + 3^n + 4^n$ là số chính phương.*
b) *Tìm $m, n \in \mathbb{N}$ sao cho $P = 2^m + 5^n$ là số chính phương.*

**Lời giải.**

a) Với $n = 1$ thì $M = 2^1 + 3^1 + 4^1 = 3^2$ là số chính phương.

Xét $n > 1$ thì $n$ là số chẵn hoặc số lẻ.

- **TH1:** $n$ là số chẵn thì $n = 2k,\, k \in \mathbb{Z}^+$. Suy ra $M = 2^{2k} + 3^{2k} + 4^{2k}$. Ta có: $4^t = (3 + 1)^t,\, t \in \mathbb{Z}^+$. Suy ra $4^t$ chia cho $3$ dư $1$. Do đó $2^{2k} = 4^k$ chia cho $3$ dư $1$, $4^{2k}$ chia cho $3$ dư $1$. Suy ra $M$ chia cho $3$ dư $2$. Suy ra $M$ không thể là số chính phương.
- **TH2:** $n$ là số lẻ thì $n = 2k + 1,\, k \in \mathbb{Z}^+$. Suy ra:
  $$M = 2^{2k+1} + 3^{2k+1} + 4^{2k+1} = 2 \cdot 4^k + 3 \cdot 9^k + 4^{2k+1}.$$
  Ta có: $3 \cdot 9^k = 3 \cdot (2 \cdot 4 + 1)^k$ chia cho $4$ dư $3$. Suy ra $M$ chia cho $4$ dư $3$. Do đó $M$ không là số chính phương. Vậy $n = 1$ thì $M$ là số chính phương.

b) Để cho $P = 2^m + 5^n$ là số chính phương, đặt $2^m + 5^n = k^2,\, k \in \mathbb{N}$.

- Nếu $m = 0 \Rightarrow 1 + 5^n = k^2$. Do đó $k^2$ là số chẵn, nên $k$ là số chẵn. Suy ra $k^2 \vdots 4$. Lại có $1 + 5^n \equiv 2 \pmod{4}$, do đó $1 + 5^n = k^2$, không xảy ra.
- Nếu $m \ne 0 \Rightarrow 2^m + 5^n = k^2 \Rightarrow k$ lẻ và $k$ không chia hết cho $5$. Ta xét hai trường hợp:
  - **TH1:** $n = 0$ thì $2^m + 1 = k^2 = (2x + 1)^2\ (x \in \mathbb{N})$. Suy ra $2^m = 4x(x + 1)$. Suy ra $x = 1$, khi đó $m = 3;\, n = 0$ (thỏa mãn). Thử lại: Với $m = 3;\, n = 0$ thì $P = 2^3 + 5^0 = 9 = 3^2$ là số chính phương.
  - **TH2:** $n \ne 0$ và $k$ không chia hết cho $5$. Suy ra $k^2 \equiv \pm 1 \pmod{5}$. Từ $2^m + 5^n = k^2 \Rightarrow 2^m \equiv \pm 1 \pmod{5}$ suy ra $m$ là số chẵn. Đặt $m = 2m_1,\, m_1 \in \mathbb{N}^*$, ta có:
    $$5^n = (k + 2^{m_1})(k - 2^{m_1}) \Rightarrow \begin{cases} k + 2^{m_1} = 5^{n_1} \\ k - 2^{m_1} = 5^{n_2} \end{cases}$$
    với $n_1 + n_2 = n,\, n_1 > n_2,\, n_1, n_2 \in \mathbb{N}$. Suy ra:
    $$2^{m_1 + 1} = 5^{n_2} \cdot (5^{n_1 - n_2} - 1) \Rightarrow 5^{n_2} = 1 \Leftrightarrow n_2 = 0 \Rightarrow n = n_1.$$
    Khi đó $2^{m_1 + 1} = 5^n - 1$.
    - Nếu $n$ là số chẵn thì $n = 2t,\, t \in \mathbb{N}$, suy ra: $2^{m_1 + 1} = 5^{2t} - 1 = 25^t - 1 \vdots 3$ (vô lý).
    - Nếu $n$ là số lẻ, thì $2^{m_1 + 1} = 5^n - 1 = 4(5^{n-1} + 5^{n-2} + \dots + 5 + 1)$. Với $n > 1$, thì $5^{n-1} + 5^{n-2} + \dots + 5 + 1$ là số lẻ lớn hơn $1$ (vô lí). Với $n = 1$, thì $2^{m_1 + 1} = 5^1 - 1 \Rightarrow m_1 = 1$. Khi đó $m = 2,\, n = 1$.

Thử lại $m = 2,\, n = 1$ thì $P = 2^2 + 5^1 = 9 = 3^2$ là số chính phương. Vậy các cặp $(m; n)$ là: $(2; 1),\, (3; 0)$.

**Bài 3.2.**
a) *Tìm tất cả các số nguyên dương $n$ để số $A = \underbrace{111\dots 1}_{2n\text{ số } 1} - \underbrace{777\dots 7}_{n\text{ số } 7}$ là số chính phương.*
b) *Cho $a_1 = 14,\, a_2 = 144,\, a_3 = 1444,\, \dots,\, a_n = 1\underbrace{444\dots 4}_{n\text{ số } 4}$ $(n \in \mathbb{N}^*)$. Tìm tất cả các số $i$ sao cho $a_i$ là số chính phương (với $i \in \mathbb{N},\, 1 \le i \le n$).*

**Lời giải.**

a) Ta có:
$$A = \frac{10^{2n} - 1}{9} - 7 \cdot \frac{10^n - 1}{9} = \frac{10^{2n} - 7 \cdot 10^n + 6}{9}.$$

- Với $n = 1$, ta có: $A = 4 = 2^2$ (thỏa mãn).
- Với $n \ge 2$, ta có: $(10^n - 4)^2 < 10^{2n} - 7 \cdot 10^n + 6 < (10^n - 3)^2$. Suy ra $A$ không là số chính phương. Vậy $n = 1$ thì $A = 2^2$ là số chính phương.

b) $a_1 = 14$, không là chính phương; $a_2 = 144 = 12^2$, $a_3 = 1444 = 38^2$ là số chính phương; $a_4 = 14444$ không là chính phương.

Xét $i \ge 5$, ta có:
$$a_i = 1\underbrace{444\dots 4}_{i\text{ số } 4} = 1\underbrace{444\dots 444}_{i - 4\text{ số } 4} \cdot 10^4 + 4444 \equiv 12 \pmod{16} \quad (*).$$

Giả sử $a_i = b^2$, suy ra $b$ là số chẵn. Từ $(*)$ suy ra $a_i = b^2 = (4q + 1111) \cdot 4 \Rightarrow b$ không chia hết cho $4$. Đặt $b = 2(2k + 1),\, k \in \mathbb{N}^*$, suy ra:
$$b^2 = 4(2k + 1)^2 = 4(4k^2 + 4k + 1) = 16k(k + 1) + 4 \equiv 4 \pmod{16} \quad (**).$$

Từ $(*)$ và $(**)$ mâu thuẫn. Vậy $i \in \{2; 3\}$ là hai số thỏa mãn để cho $a_i$ là số chính phương.

**Bài 3.3.** *Tìm tất cả các số nguyên dương $n$ có tính chất với mỗi số nguyên lẻ $a$ mà $a^2 \le n$ thì $n \vdots a$.*

**Lời giải.** Gọi $a$ là số nguyên lẻ lớn nhất mà $a^2 \le n$. Khi đó $n < (a + 2)^2$. Nếu $a \ge 7$ thì $a - 4, a - 2, a$ là các ước lẻ của $n$. Ta có các số này nguyên tố cùng nhau đôi một nên $n \vdots a(a - 2)(a - 4)$. Suy ra:
$$a(a - 2)(a - 4) \le n < (a + 2)^2 \Rightarrow a^3 - 7a^2 + 4a - 4 < 0 \Rightarrow a^2(a - 7) + 4(a - 1) < 0.$$
Vô lý (do $a \ge 7$). Do đó $a \in \{1; 3; 5\}$.

- **TH1:** $a = 1$ thì $1^2 \le n < 3^2 \Rightarrow n \in \{1; 2; 3; 4; 5; 6; 7; 8\}$.
- **TH2:** $a = 3$ thì $3^2 \le n < 5^2 \Rightarrow n \in \{9; 12; 15; 18; 21; 24\}$ (do $n \vdots 3$).
- **TH3:** $a = 5$ thì $5^2 \le n < 7^2 \Rightarrow n \in \{30; 45\}$ (do $n \vdots 15$).

Vậy $n \in \{1; 2; 3; 4; 5; 6; 7; 8; 9; 12; 15; 18; 21; 24; 30; 45\}$.

**Bài 3.4.** *Tìm số nguyên tố $p$ để $\dfrac{p + 1}{2}$ và $\dfrac{p^2 + 1}{2}$ là các số chính phương.*

**Lời giải.** Giả sử tồn tại các số $x, y \in \mathbb{Z}^+$ sao cho: $\dfrac{p + 1}{2} = x^2$ và $\dfrac{p^2 + 1}{2} = y^2$. Suy ra $p + 1 = 2x^2\ (1)$ và $p^2 + 1 = 2y^2\ (2)$. Từ $(1)$ và $(2)$ suy ra:
$$p(p - 1) = 2(y + x)(y - x) \quad (3).$$

Do đó: $2(y + x)(y - x) \vdots p\ (4)$. Mặt khác từ $(1)$ suy ra $p$ là số lẻ và $x > 1$.

Từ đó $p + 1 = 2x^2 = x^2 + x^2 > x + 1 \Rightarrow p > x$. Từ $(2)$ suy ra $y > 1$. Do đó: $p^2 + 1 = 2y^2 = y^2 + y^2 > y^2 + 1 \Rightarrow p > y$. Từ $(3)$ suy ra $y > x$. Do đó: $0 < y - x < p$.

Do đó từ $(4)$ suy ra $y + x \vdots p$, mà $0 < x + y < 2p$. Suy ra: $x + y = p$. Thay $x + y = p$ vào $(3)$ được:
$$p - 1 = 2(y - x) \Rightarrow y - x = \frac{p - 1}{2} \quad \text{và} \quad x + y = p.$$

Suy ra $x = \dfrac{p + 1}{4},\, y = \dfrac{3p - 1}{4}$. Thay $x = \dfrac{p + 1}{4}$ vào $(1)$ ta có:
$$p + 1 = 2\left(\frac{p + 1}{4}\right)^2 \Leftrightarrow (p + 1)(p - 7) = 0 \Leftrightarrow p = 7 \Rightarrow x = 2,\, y = 5.$$

Thử lại $x = 2,\, y = 5$ thỏa mãn bài toán. Vậy $p = 7$.

**Bài 3.5.** *Tìm số tự nhiên $n$ nhỏ nhất lớn hơn $1$ sao cho $(n + 1)(2n + 1)$ chia hết cho $6$ và thương là số chính phương.*

**Lời giải.** Theo đề bài có: $(n + 1)(2n + 1) = 6k^2,\, k \in \mathbb{N}$. Ta có $6k^2$ là số chẵn, $2n + 1$ là số lẻ. Suy ra $n + 1$ là số chẵn, nên $n$ là số lẻ. Đặt $n = 2m + 1,\, m \in \mathbb{N}^*$. Do đó:
$$(2m + 1 + 1)(4m + 2 + 1) = 6k^2 \Leftrightarrow (m + 1)(4m + 3) = 3k^2.$$

Lại có $\text{ƯCLN}(m + 1, 4m + 3) = 1$, $4m + 3$ không thể là số chính phương. Do đó $m + 1 = a^2,\, 4m + 3 = 3b^2,\, a, b \in \mathbb{N}^*$. Suy ra $4a^2 - 3b^2 = 1 \Leftrightarrow (2a + 1)(2a - 1) = 3b^2$.

Do $2a + 1, 2a - 1$ là $2$ số lẻ liên tiếp, nên $\text{ƯCLN}(2a + 1, 2a - 1) = 1$, suy ra:
$$\begin{cases} 2a - 1 = 3a_1^2 \\ 2a + 1 = a_2^2 \end{cases} \quad \text{hoặc} \quad \begin{cases} 2a - 1 = a_1^2 \\ 2a + 1 = 3a_2^2 \end{cases},\quad a_1, a_2 \in \mathbb{N}^*.$$

- Nếu $\begin{cases} 2a - 1 = 3a_1^2 \\ 2a + 1 = a_2^2 \end{cases} \Rightarrow a_2^2 = 3a_1^2 + 2$ (không xảy ra).
- Nếu $\begin{cases} 2a - 1 = a_1^2 \\ 2a + 1 = 3a_2^2 \end{cases} \Rightarrow a_1^2 = 3a_2^2 - 2$. Suy ra $a_1$ là số lẻ, $a_1$ không chia hết cho $3$. Ta có: $n$ nhỏ nhất $\Leftrightarrow m$ nhỏ nhất $\Leftrightarrow a$ nhỏ nhất $\Leftrightarrow a_1$ nhỏ nhất. Mà $a_1 \in \{1; 5; 7; 11; \dots\}$ nên:
  - Với $a_1 = 1 \Rightarrow a = 1 \Rightarrow m = 0 \Rightarrow n = 1$, loại vì $n > 1$.
  - Với $a_1 = 5 \Rightarrow a = 13 \Rightarrow m = 168 \Rightarrow n = 2 \cdot 168 + 1 = 337$.

Khi đó $(337 + 1) \cdot (2 \cdot 337 + 1) = 6 \cdot 195^2$ (thỏa mãn). Vậy số $n$ nhỏ nhất là $337$.

*Nhận xét.* Trong bài này ta đã sử dụng tính chất: Số chính phương không có dạng $4m + 3$ và $3n + 2$ với $m, n \in \mathbb{N}$.

**Bài 3.6.** *Cho $m, n$ là những số nguyên dương với $n > 1$. Đặt $P = m^2 n^2 - 4m + 4n$. Chứng minh rằng:*
a) *Nếu $m > n$ thì $(mn^2 - 2)^2 < n^2 P < m^2 n^4$.*
b) *Nếu $P$ là số chính phương thì $m = n$.*

**Lời giải.**

a)
- $(mn^2 - 2)^2 < n^2 P \Leftrightarrow m^2 n^4 - 4mn^2 + 4 < m^2 n^4 - 4mn^2 + 4n^3 \Leftrightarrow n^3 > 1 \Leftrightarrow n > 1$ (luôn đúng, với $n \in \mathbb{Z}^+,\, n > 1$).
- $n^2 P < m^2 n^4 \Leftrightarrow m^2 n^4 - 4mn^2 + 4n^3 < m^2 n^4 \Leftrightarrow 4n^2(-m + n) < 0 \Leftrightarrow m > n$ (luôn đúng theo giả thiết).

b) Giả sử ngược lại $m \ne n$, xét hai trường hợp:

- **TH1:** Xét $m > n$, theo phần a) ta có: $(mn^2 - 2)^2 < n^2 P < (mn^2)^2$, và do $P$ là số chính phương. Suy ra:
  $$n^2 P = (mn^2 - 1)^2 \Rightarrow m^2 n^4 - 4mn^2 + 4n^3 = m^2 n^4 - 2mn^2 + 1 \Leftrightarrow 4n^3 = 2mn^2 + 1 \quad (*).$$
  Vì $4n^3$ là số chẵn, mà $2mn^2 + 1$ là số lẻ nên $(*)$ không xảy ra.
- **TH2:** Xét $m < n$, khi đó:
  - Nếu $m \ge 2$ thì $n > 2 \Rightarrow 2mn \ge 4n \Rightarrow (mn)^2 < P = m^2 n^2 - 4m + 4n < (mn + 1)^2$, mâu thuẫn với $P$ là số chính phương.
  - Nếu $m = 1$ thì $P = n^2 + 4n - 4$. Khi đó:
    - Với $n > 2$ thì $(n + 1)^2 < P < (n + 2)^2$, mâu thuẫn với $P$ là số chính phương.
    - Với $n = 2$ thì $P = 8$ không phải là số chính phương.

Vậy nếu $P$ là số chính phương thì $m = n$.

**Bài 3.7.** *Cho $x, y$ là những số nguyên lớn hơn $1$ sao cho $4x^2 y^2 - 7x + 7y$ là số chính phương. Chứng minh rằng $x = y$.*

**Lời giải.** Ta có $x \ge 2,\, y \ge 2$. Ta sẽ chứng minh: $-4xy + 1 < -7x + 7y < 4xy + 1\ (*)$. Thật vậy:
$$-4xy + 1 < -7x + 7y \Leftrightarrow 1 + 7x < 4xy + 7y \Leftrightarrow 1 + 7x < y(4x + 7)$$
là BĐT đúng vì $1 + 7x < 2(4x + 7) \le y(4x + 7)$.

Tương tự: $-7x + 7y < 4xy + 1 \Leftrightarrow 7y < 7x + 4xy + 1$ là BĐT đúng với $x \ge 2,\, y \ge 2$.

Ta có: $(*) \Leftrightarrow 4x^2 y^2 - 4xy + 1 < 4x^2 y^2 - 7x + 7y < 4x^2 y^2 + 4xy + 1 \Leftrightarrow (2xy - 1)^2 < 4x^2 y^2 - 7x + 7y < (2xy + 1)^2$.

Mặt khác $4x^2 y^2 - 7x + 7y$ là số chính phương và do $1 < 2xy - 1 < 2xy + 1$ nên:
$$4x^2 y^2 - 7x + 7y = (2xy)^2 \Leftrightarrow x = y \quad (\text{đpcm}).$$

*Nhận xét.* Trong lời giải đã sử dụng tính chất của số chính phương là: Nếu $x$ là số chính phương mà $n^2 < x < (n + 2)^2,\, n \in \mathbb{N}$ thì $x = (n + 1)^2$.

## Một số bài toán tương tự

1. Tìm tất cả các số có $6$ chữ số thỏa mãn hai tính chất sau:
   - Số tạo thành bởi ba chữ số cuối lớn hơn số tạo thành bởi ba chữ số đầu $1$ đơn vị.
   - Là số chính phương.
2. Tìm ba số lẻ liên tiếp mà tổng bình phương là một số có bốn chữ số giống nhau.
3. Tìm số nguyên dương $n$ nhỏ nhất sao cho $n \vdots 6$ và $1000n$ là số chính phương.
4. Tìm tất cả các số có $4$ chữ số sau khi ghép vào sau số $400$ ta được một số chính phương.
5. Tìm số $\overline{xyztu}$, biết rằng: $(\overline{xy} + \overline{ztu})^2 = \overline{xyztu}$.
6. Tìm số chẵn lớn nhất có $5$ chữ số mà $3$ chữ số đầu (giữ nguyên thứ tự từ trái sang phải) tạo thành số chính phương và $3$ chữ số cuối tạo thành lập phương đúng.
7. Cho số $A = 1 \cdot 2 \cdot 3 \cdots 17$. Hãy tìm ước số lớn nhất của $A$, biết ước số đó là một số chính phương.
8. a) Cho $a = \underbrace{111\dots 1}_{n\text{ chữ số } 1};\, b = 1\underbrace{000\dots 0}_{n - 1\text{ chữ số } 0}5$. Chứng minh $ab + 1$ là số chính phương.
   b) Cho $a = \underbrace{111\dots 1}_{n\text{ chữ số } 1}2;\, b = \underbrace{111\dots 1}_{n\text{ chữ số } 1}4$. Chứng minh $ab + 1$ là số chính phương.
9. Cho $n = p^x q^y$ với $p, q$ là các số nguyên tố khác nhau, $x, y \in \mathbb{N}^*$. Biết $n^2$ có $15$ ước số. Hỏi $n^3$ có bao nhiêu ước số.
10. Cho $n$ là số tự nhiên thỏa mãn $n + 1$ và $2n + 1$ đều là số chính phương. Tìm số dư của phép chia $n^{2015} : 8$?
11. a) Tìm số tự nhiên $n$ sao cho $5^n + 12^n$ là số chính phương.
    b) Tìm số nguyên dương $n$ sao cho $2^n + 3^n$ là số chính phương.
12. Cho $2013$ số tự nhiên $1, 2, 3, \dots, 2013$. Người ta viết $2013$ số đó một cách tùy ý, mỗi số viết một lần, liền nhau tạo thành một số mới. Số đó có là số chính phương hay không? Hãy giải thích.
13. Hình vuông có cạnh là số tự nhiên có thể có diện tích bằng $\underbrace{11111\dots 1}_{20012001\text{ chữ số } 1}$ được không?
