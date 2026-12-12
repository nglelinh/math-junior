---
layout: thtt_article
title: "Dùng máy tính CASIO fx-570MS để giải phương trình và hệ phương trình đồng dư"
slug: "08-dung-may-tinh-casio-fx-570ms-giai-phuong-trinh-va-he-phuong-trinh-dong-du"
section: "Tính toán cách nào?"
author: "Mai Tấn Đạt (GV THPT Thiều Văn Chỏi, Kế Sách, Sóc Trăng)"
issue: 357
month: "03"
year: 2007
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/357/08-dung-may-tinh-casio-fx-570ms-giai-phuong-trinh-va-he-phuong-trinh-dong-du/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/357/photos/banner-tinh-toan.webp' | relative_url }}" alt="Chuyên mục Tính toán cách nào?">
</figure>

Khi hai số nguyên $a$ và $b$ chia cho $m$ ($m \in \mathbb{N}$ và $m > 1$) được cùng một số dư ta nói $a$ đồng dư với $b$ theo môđun $m$ và viết $a \equiv b \pmod{m}$. Việc tìm nghiệm của phương trình hoặc hệ phương trình đồng dư đôi lúc gặp khó khăn. Ở đây tôi giới thiệu cách để giải phương trình và hệ phương trình đồng dư nhờ máy tính bỏ túi CASIO fx-570MS.

## 1. Phương trình đồng dư bậc nhất

**Dạng:** $ax \equiv b \pmod{m}$, $a \not\equiv 0 \pmod{m}$.

**Thí dụ 1.** *Giải phương trình đồng dư $9x \equiv 6 \pmod{15}$.*

**Lời giải.** Ta biến đổi $9x \equiv 6 \pmod{15}$ thành $3x \equiv 2 \pmod{5}$, rồi tìm $x$ nhờ máy tính bỏ túi như sau:

*Cách 1.* Dùng phím `CALC`. Ta dùng ô nhớ `A` để giải. Ta nhập vào máy biểu thức:

$$\texttt{A = A + 1 : (3A - 2) ÷ 5}$$

Nhấn phím `CALC`, màn hình hiện `A?`. Ta nhập `A` ban đầu là `1` rồi nhấn các phím `=` thì có kết quả `A + 1` là `2`; `(3A - 2) ÷ 5` là `0,8`. Nhấn `=` liên tiếp đến khi `A + 1` có giá trị bằng `4` thì `(3A - 2) ÷ 5` có giá trị bằng `2` là số nguyên. Do đó ta được $x \equiv 4 \pmod{5}$.

Vậy phương trình có nghiệm:

$$\left[\begin{aligned} x &\equiv 4 \pmod{15} \\ x &\equiv 9 \pmod{15} \\ x &\equiv 14 \pmod{15}. \end{aligned}\right.$$

*Cách 2.* Dùng lập trình nhập từ bàn phím máy tính. Ta nhập vào máy biểu thức:

$$\texttt{A = A + 1 : (3A - 2) ÷ 5}$$

rồi nhấn phím `=` liên tục đến khi nào `(3A - 2) ÷ 5` có giá trị là số nguyên thì ta chọn giá trị `A + 1` khi đó. Ta được $x \equiv 4 \pmod{5}$.

*Chú ý.* Thông qua việc giải phương trình đồng dư ta có thể áp dụng giải bài toán như sau: *Tìm số nguyên dương nhỏ nhất $x$ để khi chia $nx$ cho $m$ thì được dư là $r$, trong đó $n, m, r$ là các số nguyên dương đã cho.*

## 2. Hệ phương trình đồng dư bậc nhất một ẩn

**Dạng:**

$$\begin{cases} x \equiv a_1 \pmod{m_1} \\ x \equiv a_2 \pmod{m_2} \\ \cdots \\ x \equiv a_n \pmod{m_n} \end{cases}$$

trong đó $m_1, m_2, \dots, m_n$ là các số nguyên tố sánh đôi.

**Thí dụ 2.** *Bài toán Hàn Tín điểm binh dẫn đến giải hệ phương trình*

$$\begin{cases} x \equiv 2 \pmod{3} \\ x \equiv 3 \pmod{5} \\ x \equiv 4 \pmod{7}. \end{cases}$$

**Lời giải.**

*Cách 1.* Dùng phím `CALC`. Cho ô nhớ `A` chứa số `0`. Ta nhập vào máy biểu thức:

$$\texttt{A = A + 1 : (A - 2) ÷ 3 : (A - 3) ÷ 5 : (A - 4) ÷ 7}$$

Nhấn phím `CALC` thì màn hình hiện `A?`. Ta nhập `A` ban đầu là `1` rồi nhấn các phím `=` thì ta có kết quả `A + 1` là `2`; `(A - 2) ÷ 3` là `0`; `(A - 3) ÷ 5` là `-0,2`; `(A - 4) ÷ 7` là `-0,285714285...` $\left(-\dfrac{2}{7}\right)$.

Nhấn phím `=` liên tiếp cho đến khi các giá trị của `(A - 2) ÷ 3`, `(A - 3) ÷ 5` và `(A - 4) ÷ 7` đều là những số nguyên thì ta chọn `A + 1` khi đó. Ta có khi `A + 1` có giá trị là `53` thì các giá trị của `(A - 2) ÷ 3`, `(A - 3) ÷ 5` và `(A - 4) ÷ 7` thứ tự là `17`, `19` *(lưu ý: `53 - 3 = 50`, chia 5 được `10`)*, `7` đều là những số nguyên. Do đó $x \equiv 53 \pmod{105}$ trong đó $105 = 3\cdot 5\cdot 7$.

*Cách 2.* Dùng lập trình nhập từ bàn phím máy tính. Cho ô nhớ `A` chứa số `0`. Ta nhập vào máy biểu thức:

$$\texttt{A = A + 1 : (A - 2) ÷ 3 : (A - 3) ÷ 5 : (A - 4) ÷ 7}$$

Nhấn phím `=` liên tục đến khi các giá trị của `(A - 2) ÷ 3`, `(A - 3) ÷ 5` và `(A - 4) ÷ 7` là những số nguyên thì ta chọn `A + 1` là `53`. Do đó $x \equiv 53 \pmod{105}$ trong đó $105 = 3\cdot 5\cdot 7$.

## 3. Phương trình đồng dư bậc cao

**Dạng:** $a_0 x^n + a_1 x^{n-1} + \dots + a_n \equiv 0 \pmod{m}$, trong đó $a_0 \not\equiv 0 \pmod{m}$, $n > 1, m > 1$.

**Thí dụ 3.** *Giải phương trình đồng dư $x^4 + 2x^3 - 9x + 1 \equiv 0 \pmod{5^3}$.*

**Lời giải.**

*Cách 1.* Dùng phím `CALC`. Ta cũng cho ô nhớ `A` chứa số `0`. Nhập vào máy biểu thức:

$$\texttt{A = A + 1 : (A^4 + 2A^3 - 9A + 1) ÷ 5^3}$$

Nhấn phím `CALC` trên màn hình xuất hiện `A?`. Nhập `1` rồi ấn các phím `=` thì ta có kết quả `A + 1` là `2`; `(A^4 + 2A^3 - 9A + 1) ÷ 5^3` là `0,12`. Nhấn phím `=` liên tiếp cho đến khi nhận được giá trị của `(A^4 + 2A^3 - 9A + 1) ÷ 5^3` là số nguyên thì ta chọn được `A + 1` là `57`. Ta có $x \equiv 57 \pmod{5^3}$.

*Cách 2.* Dùng lập trình nhập từ bàn phím. Ta cũng cho ô nhớ `A` chứa số `0`. Nhập vào máy biểu thức:

$$\texttt{A = A + 1 : (A^4 + 2A^3 - 9A + 1) ÷ 5^3}$$

Rồi ta nhấn liên tiếp phím `=` cho đến khi nhận được giá trị của `(A^4 + 2A^3 - 9A + 1) ÷ 5^3` là số nguyên thì ta chọn `A + 1` khi đó. Ta cũng có $x \equiv 57 \pmod{5^3}$.

Tóm lại, dù dùng phím `CALC` hay lập trình nhập từ bàn phím thì kết quả vẫn như nhau. Nhưng đôi khi dùng phím `CALC` có lợi hơn, bởi vì ở bước $n$ thì ta có thể thay đổi giá trị của `A` nhập từ bàn phím, còn cách dùng lập trình nhập từ bàn phím thì không thay đổi giá trị của `A` được mà nó tuân thủ theo lập trình đã lập. Ngoài ra cũng có thể sử dụng máy tính CASIO fx-500MS để giải.

## Bài tập áp dụng

**Bài 1.** Giải các phương trình đồng dư sau:
a) $6x \equiv 27 \pmod{33}$;
b) $9x \equiv 42 \pmod{52}$;
c) $91x \equiv 84 \pmod{143}$.

**Bài 2.** Giải các hệ phương trình đồng dư sau:

a) $\begin{cases} 3x \equiv 5 \pmod{7} \\ 2x \equiv 3 \pmod{5} \\ 5x \equiv 1 \pmod{9} \end{cases}$ \quad b) $\begin{cases} x \equiv 1 \pmod{3} \\ x \equiv 4 \pmod{6} \\ x \equiv -5 \pmod{15} \end{cases}$ \quad c) $\begin{cases} x \equiv 5 \pmod{6} \\ 7x \equiv 5 \pmod{12} \\ 17x \equiv 19 \pmod{30}. \end{cases}$

**Bài 3.** Giải các phương trình đồng dư sau:
a) $2x^2 + 3x + 1 \equiv 0 \pmod{27}$;
b) $x^3 + 2x^2 + 2x - 2 \equiv 0 \pmod{27}$;
c) $3x^3 + 2x^2 + x - 1 \equiv 0 \pmod{125}$;
d) $x^3 + 2x^2 + 3x + 9 \equiv 0 \pmod{27}$.

> **CÙNG BẠN ĐỌC VÀ CÁC BẠN CỘNG TÁC VIÊN**
> Tòa soạn đang chuẩn bị cho số THTT ra bằng tiếng Anh (số 360 tháng 6.2007). Các bạn có bài viết và đề ra cần gửi sớm về Tòa soạn. Bản thảo cần gửi hai bản: một bằng tiếng Việt, một bằng tiếng Anh. Cảm ơn các bạn. — *THTT*
