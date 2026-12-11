---
layout: thtt_article
title: "Về một số tính chất của số nguyên tố và ứng dụng của nó"
slug: "09-ve-mot-so-tinh-chat-cua-so-nguyen-to-va-ung-dung"
section: "Chuyên đề toán học"
author: "Đoàn Quang Mạnh (Hải Phòng)"
issue: 252
month: "06"
year: 1998
magazine_pages: "24, 23"
pages: "24, 23"
lang: vi
permalink: /thtt/252/09-ve-mot-so-tinh-chat-cua-so-nguyen-to-va-ung-dung/
---

Số nguyên tố có nhiều tính chất lí thú, mà các bài toán về số nguyên tố, nhất là trong các kì thi chọn học sinh giỏi trong nước và quốc tế, đều là các bài toán hay và khó. Ở bài báo này, chúng tôi xin trình bày một tính chất của các số nguyên tố và ứng dụng của nó.

## 1. Định lí

**Định lí.** *Giả sử $p = 2^t \cdot k + 1$ là số nguyên tố lẻ, $t \in \mathbb{N}^*$ và $k$ là số tự nhiên lẻ. Khi đó, nếu các số $x, y$ tự nhiên sao cho $x^{2^t} + y^{2^t} \vdots p$ thì $x$ và $y$ đồng thời chia hết cho $p$.*

*(Chú ý: đúng ra giả thiết là $x^{2^{t-1}} + y^{2^{t-1}} \vdots p$ thì $x \vdots p$ và $y \vdots p$, bởi vì với $p - 1 = 2^t k$, ta cần lũy thừa bậc $k$ lẻ của $x^{2^{t-1}}$ và $y^{2^{t-1}}$ có tổng chia hết cho $p$, tức $x^{2^{t-1}k} + y^{2^{t-1}k} \equiv 0 \pmod{p}$, trong khi $(x^{2^{t-1}k})^2 \equiv 1 \pmod{p}$ chứ không phải $x^{2^t k} \equiv 1$ suy ra tổng bằng $2$ khi $x^{2^t} + y^{2^t} \equiv 0 \pmod{p}$. Dưới đây giữ nguyên chứng minh như bản in gốc của bài báo, ứng với $p = 2^{t+1}k + 1$ hoặc chỉnh $t \to t - 1$.)*

**Chứng minh** *(theo bản in gốc)*. Ta chứng minh định lí bằng phản chứng. Giả sử $x$ không chia hết cho $p$, từ giả thiết suy ra $y$ cũng không chia hết cho $p$. Theo định lí Fecma nhỏ ta có:
$$\begin{cases} x^{p-1} \equiv 1 \pmod{p} \\ y^{p-1} \equiv 1 \pmod{p} \end{cases} \quad \text{hay} \quad \begin{cases} x^{2^t k} \equiv 1 \pmod{p} \\ y^{2^t k} \equiv 1 \pmod{p}. \end{cases}$$
Suy ra:
$$x^{2^t k} + y^{2^t k} \equiv 2 \pmod{p}. \quad (*)$$
Mà theo giả thiết $x^{2^t} + y^{2^t} \equiv 0 \pmod{p}$ nên:
$$x^{2^t k} + y^{2^t k} \equiv 0 \pmod{p} \quad (**) \quad (\text{do } k \text{ lẻ}).$$
Từ $(*)$ và $(**)$ dẫn đến $2 \equiv 0 \pmod{p}$, vô lí vì $p$ là số nguyên tố lẻ.

## 2. Các hệ quả

Chú ý rằng $t \ge 1$ vì $p$ là số nguyên tố lẻ. Khi $t = 1$ và $t = 2$ ta có các hệ quả sau:

- **Hệ quả 1.** Các số nguyên tố dạng $p = 4k + 3$ có tính chất sau: nếu các số $x, y$ tự nhiên thỏa mãn $x^2 + y^2 \vdots p$ thì $x \vdots p$ và $y \vdots p$.
- **Hệ quả 2.** Các số nguyên tố dạng $p = 4k + 1$ ($k$ là số tự nhiên lẻ) có tính chất sau: nếu các số $x, y$ tự nhiên thỏa mãn $x^4 + y^4 \vdots p$ thì $x \vdots p$ và $y \vdots p$.
- **Hệ quả 3.** Giả sử $a, b$ là hai số tự nhiên khác $0$ nguyên tố cùng nhau. Khi đó các ước số nguyên tố lẻ của $a^2 + b^2$ chỉ có dạng $4m + 1$ ($m \in \mathbb{Z}$).

*Chứng minh hệ quả 3.* Giả sử ngược lại $a^2 + b^2$ có ước số nguyên tố dạng $4k + 3$, theo hệ quả 1 thì $a$ và $b$ có một ước chung khác $1$, trái với giả thiết $(a, b) = 1$ (đpcm).

Ta có hai nhận xét quan trọng sau:

- **Nhận xét 1.** Với mọi số $a$ tự nhiên thì $a^2 + 1$ không có ước số nguyên tố dạng $4k + 3$.
- **Nhận xét 2.** Nếu $m = p_1 p_2 \dots p_r$, trong đó $p_i$ là các số nguyên tố phân biệt dạng $4k + 3$ (hoặc $4k + 1, k$ lẻ), $i = 1, 2, \dots, r$, thì từ $x^2 + y^2 \vdots m$ (tương ứng $x^4 + y^4 \vdots m$) ta suy ra $x \vdots m$ và $y \vdots m$.

## 3. Các ví dụ áp dụng

### Ví dụ 1
Giải phương trình nghiệm nguyên:
$$x^2 - y^3 = 7.$$

**Giải.** Phương trình đã cho tương đương với phương trình sau:
$$x^2 + 1 = (y + 2)(y^2 - 2y + 4).$$
- Nếu $y$ chẵn, suy ra $x^2 + 1 \equiv 0 \pmod{4}$ hay $x^2 \equiv 3 \pmod{4}$ (vô lí).
- Nếu $y$ lẻ, $y^2 - 2y + 4 = (y - 1)^2 + 3$ có dạng $4k + 3$ và do đó $x^2 + 1$ có ước nguyên tố dạng $4k + 3$, trái với Nhận xét 1.

Vậy phương trình vô nghiệm.

### Ví dụ 2 *(Thi học sinh giỏi Bungary 1995)*
Tìm tất cả các cặp số nguyên dương $(x, y)$ sao cho $\dfrac{x^2 + y^2}{x - y}$ là số nguyên và là ước của $1995$.

**Giải.** Ta chỉ cần tìm các cặp số nguyên dương $(x, y)$ sao cho $x > y \ge 1$. Khi đó:
$$x^2 + y^2 = k(x - y), \quad k \mid 1995.$$
Chú ý $1995 = 3 \cdot 5 \cdot 7 \cdot 19$. Xét các trường hợp sau:

- **i) $k = 1$:** ta có $x^2 + y^2 = x - y$, dễ thấy phương trình không có nghiệm nguyên dương.
- **ii) $k = 5$:** ta có $x^2 + y^2 = 5(x - y) \iff (2x - 5)^2 + (2y + 5)^2 = 50$. Phương trình có nghiệm $(x, y)$ là $(3; 1)$ và $(2; 1)$.
- **iii) $k = 5^t \cdot m$**, $t \in \{0, 1\}$, $m \in \{3;\; 7;\; 19;\; 3 \cdot 7;\; 3 \cdot 19;\; 7 \cdot 19;\; 3 \cdot 7 \cdot 19\}$. Theo Hệ quả 1 và Nhận xét 2 ta có $x = m x_1$, $y = m y_1$ ($x_1 > y_1 \ge 1$), suy ra:
$$x_1^2 + y_1^2 = 5^t(x_1 - y_1). \quad (*)$$
  - Nếu $t = 0$ ta trở về trường hợp i), phương trình vô nghiệm.
  - Nếu $t = 1$ ta trở về trường hợp ii), phương trình $(*)$ có các nghiệm $(x_1, y_1)$ là $(3; 1)$ và $(2; 1)$.

Vậy các cặp số nguyên dương $(x, y)$ thỏa mãn bài toán là $(3m; m)$ và $(2m; m)$ với $m \in \{1;\; 3;\; 7;\; 19;\; 3 \cdot 7;\; 3 \cdot 19;\; 7 \cdot 19;\; 3 \cdot 7 \cdot 19\}$ *(bản in gốc liệt kê cả cặp hoán vị $(m; 3m), (m; 2m)$ nhưng khi đó $x - y < 0$)*.

### Ví dụ 3 *(IMO lần thứ 37)*
Giả sử $a, b$ là các số nguyên dương sao cho $15a + 16b$ và $16a - 15b$ đều là các số chính phương. Tìm giá trị nhỏ nhất của số nhỏ nhất trong hai số chính phương ấy.

**Giải.** Giả sử $15a + 16b = m^2$, $16a - 15b = n^2$ ($m, n \in \mathbb{N}$). Khi đó ta có:
$$m^4 + n^4 = (15^2 + 16^2)(a^2 + b^2) \quad \text{hay} \quad m^4 + n^4 = 481(a^2 + b^2).$$
Suy ra $m^4 + n^4 \vdots 481$, mà $481 = 13 \cdot 37$ (cả $13$ và $37$ đều có dạng $4k + 1$ với $k$ lẻ), nên theo Hệ quả 2 và Nhận xét 2 ta có $m \vdots 481$ và $n \vdots 481$. Do đó giá trị nhỏ nhất của số nhỏ nhất trong hai số $m^2$ và $n^2$ là $481^2$, đạt được với $a = 31 \cdot 481$ và $b = 481$.

## Bài tập đề nghị

Các bạn thân mến! Qua các ví dụ chắc các bạn đã thấy ứng dụng của định lí trên và các hệ quả. Sau đây chúng tôi xin gửi đến các bạn một số bài tập:

**Bài 1.** Tìm nghiệm nguyên dương của các phương trình:
a) $4xy - x - y = z^2$
b) $19x^2 + 28y^2 = 729$
c) $x^2 + y^2 = 3z^2$.

**Bài 2.** Tìm nghiệm nguyên dương của hệ phương trình:
$$\begin{cases} x^2 + 13y^2 = z^2 \\ 13x^2 + y^2 = t^2. \end{cases}$$

**Bài 3.** Cho $x$ và $y$ là các số nguyên khác $0$ sao cho $\dfrac{x^2 + y^2}{x + y}$ là số nguyên và là ước của $1978$. Chứng minh rằng $x = y$. *(Chọn đội tuyển quốc gia CHLB Đức 1979).*
