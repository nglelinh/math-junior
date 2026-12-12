---
layout: thtt_article
title: "Sử dụng máy tính cầm tay giải phương trình bậc bốn, áp dụng giải phương trình, bất phương trình, hệ phương trình trong kì thi THPT Quốc gia"
slug: 11-su-dung-may-tinh-cam-tay-giai-phuong-trinh-bac-bon
section: "Diễn đàn dạy học Toán"
author: "Vũ Nguyên Duy (GV THPT chuyên Huỳnh Mẫn Đạt, Kiên Giang)"
issue: 464
month: "02"
year: 2016
magazine_pages: "30–32"
pages: [32, 33, 34]
lang: vi
permalink: /thtt/464/11-su-dung-may-tinh-cam-tay-giai-phuong-trinh-bac-bon/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/photos/header-diendan-dayhoc.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

Trong đề thi THPT Quốc Gia, câu giải phương trình, bất phương trình, hệ phương trình thường khó trong việc định hướng phương pháp giải. Trước đây, khi giải toán chúng ta thường tránh việc đưa về phương trình bậc cao vì cách giải quá khó hoặc không có phương pháp giải tổng quát. Tuy nhiên với sự giúp đỡ của máy tính cầm tay (MTCT) bằng việc tìm được các nghiệm gần đúng của phương trình có thể giúp chúng ta định hướng một cách dễ dàng khi giải phương trình bậc cao, đặc biệt là bậc chẵn.

### Phương pháp
Nhắc lại định lý Viète cho phương trình bậc $4$.

*Cho phương trình:* $ax^4 + bx^3 + cx^2 + dx + e = 0$ ($a \ne 0$). *Gọi $x_1, x_2, x_3, x_4$ là các nghiệm của phương trình trên, theo định lý Viète ta có:*

$$S_1 + S_2 = x_1 + x_2 + x_3 + x_4 = -\frac{b}{a}; \qquad P_1 \cdot P_2 = x_1 x_2 x_3 x_4 = \frac{e}{a}.$$

Dùng MTCT tìm $2$ nghiệm hoặc $3$ nghiệm (bằng cách nhập biểu thức vế trái của phương trình và dùng hai phím `SHIFT SOLVE`). Sau đó, ta tính tổng và tích $2$ nghiệm trong số đó rồi dùng định lý Viète đảo đưa về tam thức bậc hai, từ đó suy ra tam thức bậc hai còn lại, và ta có kết quả như sau

$$ax^4 + bx^3 + cx^2 + dx + e = 0 \Leftrightarrow a(x^2 - S_1x + P_1)(x^2 - S_2x + P_2) = 0.$$

---

### Thí dụ 1
Giải phương trình $21x^4 - 43x^3 - 45x^2 + 54x + 8 = 0$.

**Nháp:** Nhập biểu thức và bấm `SHIFT SOLVE` ta dò được $3$ nghiệm là $A = -0{,}135041612$, $B = -1{,}221404919$, $C = 2{,}468374946$.

Kiểm tra bằng máy tính ta thấy: $P_1 = A \times C = -\dfrac{1}{3}$ và $S_1 = A + C = \dfrac{7}{3}$.

Theo định lý Viète:

$$\begin{cases} S_1 + S_2 = \dfrac{43}{21} \\ P_1 P_2 = \dfrac{8}{21} \end{cases} \Rightarrow \begin{cases} S_2 = \dfrac{43}{21} - \dfrac{7}{3} = -\dfrac{2}{7} \\ P_2 = \dfrac{8}{21} : \left(-\dfrac{1}{3}\right) = -\dfrac{8}{7}. \end{cases}$$

**Lời giải.** Phương trình ban đầu tương đương với:

$$21\left(x^2 - \frac{7}{3}x - \frac{1}{3}\right)\left(x^2 + \frac{2}{7}x - \frac{8}{7}\right) = 0.$$

Từ đó, ta tìm được bốn nghiệm của phương trình là $\dfrac{7 \pm \sqrt{61}}{6};\; \dfrac{-1 \pm \sqrt{57}}{7}$.

Tuy nhiên, không phải lúc nào phương trình cũng có nghiệm mà tổng và tích của chúng đều là số hữu tỷ, có thể là số vô tỷ nhưng MTCT không hiển thị biểu thức chứa căn được khi dùng chức năng `SHIFT SOLVE`, lúc này ta phải dùng MTCT dò tìm các chữ số thập phân sau dấu phẩy của các số $\sqrt{2}, \sqrt{3}, \sqrt{5}, \dots$

---

### Thí dụ 2
Giải phương trình $x^4 + 4x^3 + 3x^2 - 12x - 16 = 0$.

**Nháp:** Dùng máy tính bỏ túi dò được $2$ nghiệm là $-1{,}458692994$ và $1{,}694760971$.

Nhận xét: $S_1 = -1{,}458692994 + 1{,}694760971 = 0{,}236067977$.

Kết quả trên không phải là số hữu tỷ, nên ta dò số vô tỷ từ $\sqrt{2}$ trở lên và thấy $\sqrt{5} = 2{,}236067977$ suy ra $S_1 = 0{,}236067977 = \sqrt{5} - 2$.

$$P_1 = -1{,}458692994 \times 1{,}694760971 = -2{,}472135955.$$

Nhận xét: Vì $-0{,}236067977 \times 2 = -0{,}472135954$, nên $P_1 = -2{,}472135955 = -2(\sqrt{5} - 2) - 2 = 2 - 2\sqrt{5}$.

Suy ra $x^4 + 4x^3 + 3x^2 - 12x - 16 = \left(x^2 - (\sqrt{5} - 2)x + 2 - 2\sqrt{5}\right)(x^2 - S_2x + P_2)$;

$$S_1 + S_2 = -4 \Rightarrow S_2 = -4 - (\sqrt{5} - 2) = -2 - \sqrt{5}; \qquad P_1 \cdot P_2 = -16 \Rightarrow P_2 = \frac{-16}{2 - 2\sqrt{5}} = 2 + 2\sqrt{5}.$$

**Lời giải.** Ta có:

$$x^4 + 4x^3 + 3x^2 - 12x - 16 = 0 \Leftrightarrow \left(x^2 - (\sqrt{5} - 2)x + 2 - 2\sqrt{5}\right)\left(x^2 + (2 + \sqrt{5})x + 2 + 2\sqrt{5}\right) = 0.$$

Vậy phương trình ban đầu có $2$ nghiệm là $\dfrac{\sqrt{5} - 2 \pm \sqrt{4\sqrt{5} - 1}}{2}$.

*Trong kỳ thi Đại học năm 2013, đề khối D có bài giải phương trình lôgarit gây không ít khó khăn cho các thí sinh, thậm chí không giải được vì nếu đặt ẩn phụ $t = \sqrt{x}$ sẽ đưa về phương trình bậc bốn không có nghiệm hữu tỉ.*

---

### Thí dụ 3 *(Đại học khối D năm 2013)*
Giải phương trình

$$2\log_2 x + \log_{\frac{1}{2}}(1 - \sqrt{x}) = \frac{1}{2}\log_{\sqrt{2}}(x - 2\sqrt{x} + 2).$$

**Lời giải.** Điều kiện xác định: $0 < x < 1$.

Phương trình ban đầu tương đương với $x^2 = (1 - \sqrt{x})(x - 2\sqrt{x} + 2)$.

Đặt $t = \sqrt{x},\; 0 < t < 1$, ta được phương trình:

$$t^4 + t^3 - 3t^2 + 4t - 2 = 0 \qquad (*)$$

PT $(*)$ tương đương với phương trình

$$(t^2 + 2t - 2)(t^2 - t + 1) = 0 \Leftrightarrow t = -1 + \sqrt{3} \quad (0 < t < 1).$$

Vậy phương trình ban đầu có một nghiệm là $x = t^2 = 4 - 2\sqrt{3}$.

**Lời bàn.** Từ phương trình $(*)$ dò được $2$ nghiệm là $0{,}7320508076$ và $-2{,}732050808$.

Ta có: $0{,}7320508076 + (-2{,}732050808) = -2$; $0{,}7320508076 \times (-2{,}732050808) = -2$.

$$t^4 + t^3 - 3t^2 + 4t - 2 = (t^2 + 2t - 2)(t^2 - S_2t + P_2)$$

$$S_1 + S_2 = -1 \Rightarrow S_2 = -1 - (-2) = 1; \qquad P_1 \cdot P_2 = -2 \Rightarrow P_2 = \frac{-2}{-2} = 1.$$

Do đó $t^4 + t^3 - 3t^2 + 4t - 2 = (t^2 + 2t - 2)(t^2 - t + 1)$.

---

## Áp dụng vào giải bất phương trình

### Thí dụ 4 *(Đề minh họa kỳ thi THPT Quốc gia)*
Giải bất phương trình sau:

$$\sqrt{x^2 + x} + \sqrt{x - 2} \ge \sqrt{3(x^2 - 2x - 2)}.$$

**Lời giải.** Điều kiện xác định: $x \ge 1 + \sqrt{3}$.

Bình phương hai vế ta được:

$$x^2 + 2x - 2 + 2\sqrt{x(x + 1)(x - 2)} \ge 3(x^2 - 2x - 2).$$

Thu gọn về: $\sqrt{x(x + 1)(x - 2)} \ge x^2 - 4x - 2$.

Ta sẽ xét dấu của hàm số: $f(x) = \sqrt{x(x + 1)(x - 2)} - (x^2 - 4x - 2)$.

Trước hết ta tìm nghiệm của $f(x) = 0$:

$$\sqrt{x(x + 1)(x - 2)} = x^2 - 4x - 2 \Leftrightarrow \begin{cases} x^2 - 4x - 2 \ge 0 \\ x(x + 1)(x - 2) = (x^2 - 4x - 2)^2 \end{cases}$$

$$\Leftrightarrow \begin{cases} x^2 - 4x - 2 \ge 0 \\ x^4 - 9x^3 + 13x^2 + 18x + 4 = 0 \quad (*) \end{cases} \Leftrightarrow \begin{cases} x^2 - 4x - 2 \ge 0 \\ (x^2 - 6x - 4)(x^2 - 3x - 1) = 0 \end{cases}$$

$$\Leftrightarrow \begin{cases} x \le 2 - \sqrt{6} \text{ hoặc } x \ge 2 + \sqrt{6} \\ x = 3 \pm \sqrt{13};\; x = \dfrac{3 \pm \sqrt{13}}{2}. \end{cases}$$

Kết hợp với điều kiện ban đầu ta có được nghiệm của $f(x)$ là $x = 3 + \sqrt{13}$.

Ta có $f(x)$ liên tục trên $[1 + \sqrt{3}; +\infty)$ nên có bảng xét dấu:

| $x$ | $1 + \sqrt{3}$ | | $3 + \sqrt{13}$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $f(x)$ | | $+$ | $0$ | $-$ | |

Vậy $f(x) \ge 0 \Leftrightarrow x \in [1 + \sqrt{3};\; 3 + \sqrt{13}]$.

**Lời bàn:** Từ phương trình $(*)$ dò được $4$ nghiệm là: $A = -0{,}302775637;\; B = -0{,}605551275;\; C = 6{,}605551275;\; D = 3{,}302775638$.

*Nhận xét:* $S_1 = B + C = 6,\; P_1 = B \cdot C = -4;\; S_2 = A + D = 3,\; P_2 = A \cdot D = -1$. Vậy $x^4 - 9x^3 + 13x^2 + 18x + 4 = (x^2 - 6x - 4)(x^2 - 3x - 1) = 0$.

---

## Áp dụng trong giải hệ phương trình

### Thí dụ 5 *(Đề thi thử của Trường THPT Trần Phú, Thanh Hóa)*
Giải hệ phương trình:

$$\begin{cases} 2y^3 + y + 2x\sqrt{1 - x} = 3\sqrt{1 - x} & (1) \\ \sqrt{9 - 4y^2} = 2x^2 + 6y^2 - 7 & (2) \end{cases}$$

**Lời giải.** Điều kiện xác định: $x \le 1;\; -\dfrac{3}{2} \le y \le \dfrac{3}{2}$.

$$(1) \Leftrightarrow 2y^3 + y = -2x\sqrt{1 - x} + 3\sqrt{1 - x} \Leftrightarrow 2y^3 + y = 2(1 - x)\sqrt{1 - x} + \sqrt{1 - x} \qquad (3)$$

Xét hàm $f(t) = 2t^3 + t$; $f'(t) = 6t^2 + 1 > 0\;\; \forall t \in \mathbb{R}$ nên $f(t)$ đồng biến trên $\mathbb{R}$.

Vì vậy, $(3) \Leftrightarrow f(y) = f(\sqrt{1 - x}) \Leftrightarrow y = \sqrt{1 - x} \Leftrightarrow \begin{cases} y \ge 0 \\ y^2 = 1 - x. \end{cases}$

Thay vào $(2)$ ta được $\sqrt{4x + 5} = 2x^2 - 6x - 1$

$$\Leftrightarrow \begin{cases} 2x^2 - 6x - 1 \ge 0 \\ x^4 - 6x^3 + 8x^2 + 2x - 1 = 0 \end{cases} \Leftrightarrow \begin{cases} 2x^2 - 6x - 1 \ge 0 \\ (x^2 - 2x - 1)(x^2 - 4x + 1) = 0 \end{cases} \Leftrightarrow \left[\begin{array}{l} x = 1 - \sqrt{2} \\ x = 2 + \sqrt{3}. \end{array}\right.$$

Kết hợp với điều kiện ban đầu ta được $x = 1 - \sqrt{2}$.

Vậy hệ có $2$ nghiệm $(x; y)$ là $(1 - \sqrt{2}; \sqrt[4]{2})$ và $(1 - \sqrt{2}; -\sqrt[4]{2})$ *(lưu ý với điều kiện $y \ge 0$ nhận nghiệm $(1 - \sqrt{2}; \sqrt[4]{2})$)*.

---

## Thử với phương trình bậc cao hơn

### Thí dụ 6 *(Kỳ thi THPT Quốc gia 2015)*
Giải phương trình

$$\frac{x^2 + 2x - 8}{x^2 - 2x + 3} = (x + 1)(\sqrt{x + 2} - 2).$$

**Lời giải.** Điều kiện xác định: $x \ge -2$.

$$\text{PT} \Leftrightarrow \frac{(x - 2)(x + 4)}{x^2 - 2x + 3} = (x + 1)\frac{x - 2}{\sqrt{x + 2} + 2} \Leftrightarrow \left[\begin{array}{l} x = 2 \\ (x + 4)(\sqrt{x + 2} + 2) = (x + 1)(x^2 - 2x + 3) \quad (1) \end{array}\right.$$

$$(1) \Leftrightarrow (x + 4)\sqrt{x + 2} = x^3 - x^2 - x - 5.$$

Với điều kiện $x \ge -2$ thì $x + 4 > 0$. Do đó phương trình này tương đương với

$$\begin{cases} x^3 - x^2 - x - 5 \ge 0 \\ x^6 - 2x^5 - x^4 - 9x^3 + x^2 - 22x - 7 = 0 \quad (2) \end{cases} \Leftrightarrow \begin{cases} x^3 - x^2 - x - 5 \ge 0 \\ (x^2 - 3x - 1)(x^4 + x^3 + 3x^2 + x + 7) = 0 \end{cases} \quad (3)$$

Nhận xét: $x^4 + x^3 + x^2 \ge 0\;\; \forall x$, $2x^2 + x + 7 > 0\;\; \forall x$ nên $x^4 + x^3 + 3x^2 + x + 7 > 0$.

Do đó

$$(3) \Leftrightarrow \begin{cases} x^3 - x^2 - x - 5 \ge 0 \\ x^2 - 3x - 1 = 0 \end{cases} \Leftrightarrow x = \frac{3 + \sqrt{13}}{2} \quad (\text{thỏa điều kiện ban đầu}).$$

Vậy phương trình ban đầu có $2$ nghiệm là $x = 2;\; x = \dfrac{3 + \sqrt{13}}{2}$.

*Chú ý:* Ta dò được $2$ nghiệm của $(2)$ là $A = -0{,}3027756377,\; B = 3{,}302775638$ và $A + B = 3,\; A \cdot B = -1$.

*Qua các thí dụ trên chúng ta thấy với cách giải đưa về tìm nghiệm phương trình bậc bốn hoặc bậc cao hơn tuy không phải là một phương pháp hay, thậm chí cồng kềnh nặng về tính toán, dễ sai nhưng nhờ vào MTCT, nó trở thành phương pháp vô cùng hiệu quả cho những thí sinh không biết cách giải nào khác tốt hơn.*

---

## Bài tập vận dụng

1. Giải phương trình: $8x - 5(5x^2 - 1)^2 = -8$.
2. Giải phương trình: $(x + 3)\sqrt{-x^2 - 8x + 48} = x - 24$.
3. Giải bất phương trình: $x^2 + 5x < 4\left(1 + \sqrt{x(x^2 + 2x - 4)}\right)$.
4. *(Đại học khối B – 2014).* Giải hệ phương trình

$$\begin{cases} (1 - y)\sqrt{x - y} + x = 2 + (x - y - 1)\sqrt{y} \\ 2y^2 - 3x + 6y + 1 = 2\sqrt{x - 2y} - \sqrt{4x - 5y - 3}. \end{cases}$$
