---
layout: thtt_article
title: "Một vài ứng dụng của thuật toán Horner"
slug: 08-mot-vai-ung-dung-cua-thuat-toan-horner
section: "Bạn có biết?"
author: "Phạm Đăng Long (Khoa Toán - Cơ - Tin học, ĐHKHTN, ĐHQG Hà Nội)"
issue: 512
month: "02"
year: 2020
magazine_pages: "32–36"
pages: [34, 35, 36, 37, 38]
lang: vi
permalink: /thtt/512/08-mot-vai-ung-dung-cua-thuat-toan-horner/
---

<figure class="thtt-fig thtt-header">
<img src="{{ '/public/thtt/512/photos/header-ban-co-biet.webp' | relative_url }}" alt="Chuyên mục Bạn có biết?">
</figure>

Phương pháp Horner là một thuật toán để biến đổi đa thức. Phương pháp được đặt tên theo nhà toán học người Anh *William George Horner* (thế kỷ 19), mặc dù phương pháp này đã được biết đến trước đó bởi *Paolo Ruffini* và $600$ năm trước bởi nhà toán học Trung Quốc *Tần Cửu Thiều* (bản in ghi *Tần Cửu Thiên*). Cốt lõi của phương pháp Horner là dựa trên việc phân tích đa thức thành dạng tính toán đỡ phức tạp hơn nhiều so với cách tính toán thông thường.

## 1. Khái niệm chung

### 1.1. Đa thức bình thường

Cho đa thức bậc $n, n > 0$:

$$P(x) = a_n x^n + a_{n-1} x^{n-1} + \cdots + a_0, \quad a_n \ne 0 \quad (1),$$

ở đây $a_i, i = 0, 1, 2, \ldots, n$ là các hằng số thực hay phức. Cách tính thông thường theo trình tự nhân chia trước, cộng trừ sau mất tới $\dfrac{n^2 + 3n}{2}$ phép tính.

Horner phân tích đa thức (1) như sau:

$$P(x) = (\cdots(a_n x + a_{n-1})x + \cdots + a_1)x + a_0 \quad (2).$$

Khi đó số phép tính chỉ là $2n$ phép. Chẳng hạn với $P(x) = ax^3 + bx^2 + cx + d, a \ne 0$ (3), cách bình thường cần $9$ phép tính, còn theo Horner chỉ cần $6$ phép tính. Với bậc $100$, bình thường mất $5150$ phép tính, còn theo Horner chỉ phải thực hiện $200$ phép tính.

Thuật toán tính giá trị đa thức (1) theo code `C++`:

```cpp
float P = 0; int i;
for (i = n; i >= 0; i--) P = P * x + a[i];
```

Với đa thức bậc thấp, ta dùng lược đồ Horner. Chẳng hạn với đa thức bậc ba (3):

| | $a$ | $b$ | $c$ | $d$ |
|---|---|---|---|---|
| $x$ | $P = a$ | $P = Px + b$ | $P = Px + c$ | $P = Px + d$ |

**Thí dụ 1.** *Xét xem số $2$ có là nghiệm của phương trình $P(x) = 4x^3 - 5x^2 + 3x + 1 = 0$ hay không?*

*Hướng dẫn.* Lược đồ Horner:

| | $4$ | $-5$ | $3$ | $1$ |
|---|---|---|---|---|
| $2$ | $4$ | $3$ | $9$ | $19$ |

Kết quả $P(2) = 19 \ne 0$ nên $2$ không là nghiệm của phương trình đã cho.

**Thí dụ 2.** *Tính $P(\pi)$ biết $P(x) = -4{,}13x^3 - 5{,}31x^2 + 3{,}11x + 1{,}123$.*

*Hướng dẫn.* Thực hiện lặp trên máy tính bỏ túi (Vinacal 570ES PLUS II hoặc Casio FX570MS):
- Bước 1: Bấm `-4.13 =` $\Rightarrow \text{Ans} = -4{,}13$.
- Bước 2: Bấm `× π + 5.31 =` $\Rightarrow \text{Ans} = -7{,}664777659$ *(lưu ý bản in bấm `+5.31` cho hệ số $-5{,}31$)*.
- Bước 3: Bấm `× π + 3.11 =` $\Rightarrow \text{Ans} = -20{,}96960919$.
- Bước 4: Bấm `× π + 1.123 =` $\Rightarrow \text{Ans} = -64{,}75497016719$.

### 1.2. Đa thức "kéo dài"

Khi cần tính giá trị của đa thức "kéo dài" thêm phần đối số mũ âm:

$$Q(x) = a_n x^n + a_{n-1} x^{n-1} + \cdots + a_0 + b_1 x^{-1} + b_2 x^{-2} + \cdots + b_m x^{-m}, \quad b_m \ne 0,$$

ta thực hiện 3 bước:
- *Bước 1:* Nhân $Q(x)$ với $x^m$ được đa thức $P(x)$ bậc $n + m$.
- *Bước 2:* Dùng thuật toán Horner tính $P(x)$.
- *Bước 3:* Chia kết quả $P(x)$ cho $x^m$.

**Thí dụ 3.** *Xét xem số $2$ có là nghiệm của phương trình $G(x) = x^3 + x - 10 + x^{-1} - 2x^{-2} = 0$ hay không?*

*Hướng dẫn.* Nhân với $x^2$ được $P(x) = x^5 + x^3 - 10x^2 + x - 2$. Dùng lược đồ Horner với $x = 2$:

| | $1$ | $0$ | $1$ | $-10$ | $1$ | $-2$ |
|---|---|---|---|---|---|---|
| $2$ | $1$ | $2$ | $5$ | $0$ | $1$ | $0$ |

Kết quả $P(2) = 0 \Rightarrow Q(2) = 0$ nên $2$ là nghiệm của phương trình đã cho.

## 2. Đổi số từ hệ đếm khác thập phân sang hệ thập phân

### 2.1. Đổi số từ hệ nhị phân (BIN) sang hệ thập phân (DEC)

a) *Số nhị phân nguyên:* $(b_n b_{n-1} \ldots b_0)_2 = b_n 2^n + b_{n-1} 2^{n-1} + \cdots + b_0$ ($b_n \ne 0$, $b_k \in \{0, 1\}$).

**Thí dụ 4.** *Đổi $N = (111100101)_2$ sang hệ thập phân.*

| | $1$ | $1$ | $1$ | $1$ | $0$ | $0$ | $1$ | $0$ | $1$ |
|---|---|---|---|---|---|---|---|---|---|
| $2$ | $1$ | $3$ | $7$ | $15$ | $30$ | $60$ | $121$ | $242$ | $485$ |

Đáp số: $485$.

b) *Số nhị phân không nguyên:* $(b_n b_{n-1} \ldots b_0 . c_1 c_2 \ldots c_m)_2 = b_n 2^n + \cdots + b_0 + c_1 2^{-1} + \cdots + c_m 2^{-m}$.

**Thí dụ 5.** *Đổi $N = (111100.101)_2$ sang hệ thập phân.*

*Hướng dẫn.* Dịch dấu phẩy sang phải $3$ vị trí (tăng $2^3 = 8$ lần), đổi $(111100101)_2 = 485$, rồi chia $8$ được $60{,}625$. Đáp số: $60{,}625$.

### 2.2. Đổi số từ hệ bát phân (OCT) sang hệ thập phân (DEC)

a) *Số bát phân nguyên:* $(B_n B_{n-1} \ldots B_0)_8 = B_n 8^n + B_{n-1} 8^{n-1} + \cdots + B_0$.

**Thí dụ 6.** *Đổi $N = (423174)_8$ sang hệ thập phân.*

| | $4$ | $2$ | $3$ | $1$ | $7$ | $4$ |
|---|---|---|---|---|---|---|
| $8$ | $4$ | $34$ | $275$ | $2201$ | $17615$ | $140924$ |

Đáp số: $140924$.

b) *Số bát phân không nguyên:*

**Thí dụ 7.** *Đổi $N = (423.174)_8$ sang hệ thập phân.*

*Hướng dẫn.* Bỏ dấu phẩy đổi $(423174)_8 = 140924$, rồi chia $8^3 = 512$ được $275{,}2421875$. Đáp số: $275{,}2421875$.

### 2.3. Đổi số từ hệ thập lục phân (HEX) sang hệ thập phân (DEC)

Các chữ số lục thập phân là $0, 1, \ldots, 9, A=10, B=11, C=12, D=13, E=14, F=15$.

**Thí dụ 8.** *Đổi $N = (1F016B)_{16}$ sang hệ thập phân.*

| | $1$ | $15$ | $0$ | $1$ | $6$ | $11$ |
|---|---|---|---|---|---|---|
| $16$ | $1$ | $31$ | $496$ | $7937$ | $126998$ | $2031979$ |

Đáp số: $2031979$.

**Thí dụ 9.** *Đổi $N = (1F0.16B)_{16}$ sang hệ thập phân.*

*Hướng dẫn.* Bỏ dấu phẩy đổi $(1F016B)_{16} = 2031979$, chia cho $16^3 = 4096$ được $496{,}08862304688$. Đáp số: $496{,}08862304688$.

## 3. Đổi số từ hệ đếm thập phân sang hệ khác

a) *Đổi số nguyên từ hệ thập phân sang hệ nhị phân:*

**Thí dụ 10.** *Đổi số tự nhiên $N = 13$ ở hệ thập phân sang hệ nhị phân.*

*Hướng dẫn.* Viết $13 = b_3 2^3 + b_2 2^2 + b_1 2 + b_0 = (b_3 2^2 + b_2 2 + b_1)2 + b_0$. Chia liên tiếp cho $2$: $13 = 6 \cdot 2 + 1$, $6 = 3 \cdot 2 + 0$, $3 = 1 \cdot 2 + 1$, $1 = 0 \cdot 2 + 1$. Ghép các số dư từ dưới lên trên được $1101_2$ *(bản in ghi nhầm $1102_2$)*.

b) *Đổi số không nguyên từ hệ thập phân sang hệ nhị phân:* Với $0 < r < 1$, viết $r = c_1 2^{-1} + c_2 2^{-2} + \cdots$ (4), nhân lặp với $2$ và tách phần nguyên.

**Thí dụ 11.** *Đổi $R = 0{,}3$ sang hệ nhị phân.*

*Hướng dẫn.* $0{,}3 \times 2 = 0{,}6$ (tách $0$); $0{,}6 \times 2 = 1{,}2$ (tách $1$); $0{,}2 \times 2 = 0{,}4$ (tách $0$); $0{,}4 \times 2 = 0{,}8$ (tách $0$); $0{,}8 \times 2 = 1{,}6$ (tách $1$); lặp lại vô hạn. Đáp số: $0{,}3 = 0.(01001)_2$.

**Thí dụ 12.** *Đổi $R = 12{,}3$ sang hệ nhị phân, lấy $3$ chữ số sau dấu phẩy.*

*Hướng dẫn.* Nhân $12{,}3$ với $2^3 = 8$ được $98{,}4$, lấy phần nguyên $98 = 1100010_2$ *(bản in ghi $1100110_2$)*, rồi dịch dấu phẩy sang trái $3$ vị trí.

c–f) *Đổi sang hệ bát phân (OCT) và thập lục phân (HEX):* Hoàn toàn tương tự, thay cơ số $2$ bằng $8$ hoặc $16$ (với các số dư $10, \ldots, 15$ đổi thành $A, \ldots, F$).

## 4. Thêm một điều lý thú rút ra từ thuật toán Horner

Thực hiện xong thuật toán Horner, ta không những thu được giá trị $P(\alpha)$ (số dư khi chia $P(x)$ cho $x - \alpha$ theo định lý Bézout: $P(x) = Q(x)(x - \alpha) + R$ với $R = P(\alpha)$), mà còn thu được luôn bộ hệ số của đa thức thương $Q(x)$.

**Thí dụ 13.** *Chia đa thức $x^3 + x^2 - 12$ cho $x + 2$ bằng lược đồ Horner.*

| | $1$ | $1$ | $0$ | $-12$ |
|---|---|---|---|---|
| $-2$ | $1$ | $-1$ | $2$ | $-16$ |

Kết quả $P(-2) = -16$ là số dư, bộ số $(1, -1, 2)$ là hệ số đa thức thương $Q(x)$, tức là:

$$x^3 + x^2 - 12 = (x^2 - x + 2)(x + 2) - 16.$$

Tổng quát, với đa thức (1), bộ số $b_n = a_n, b_k = b_{k+1}\alpha + a_k$ ($k = n - 1, \ldots, 1, 0$) cho đa thức thương $Q(x) = b_n x^{n-1} + b_{n-1} x^{n-2} + \cdots + b_1$ và số dư $b_0 = P(\alpha)$.
