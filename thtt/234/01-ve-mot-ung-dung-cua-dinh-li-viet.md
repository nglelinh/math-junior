---
layout: thtt_article
title: "Về một ứng dụng của định lí Viét"
slug: "01-ve-mot-ung-dung-cua-dinh-li-viet"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Đức Tấn (TP Hồ Chí Minh)"
issue: 234
month: "12"
year: 1996
magazine_pages: "1"
pages: "1"
lang: vi
permalink: /thtt/234/01-ve-mot-ung-dung-cua-dinh-li-viet/
---

**Định lí Viét (hệ thức Viét):** Nếu phương trình bậc hai $ax^2 + bx + c = 0$ có hai nghiệm $x_1; x_2$ thì tổng và tích hai nghiệm đó là
$$S = x_1 + x_2 = -\frac{b}{a}; \qquad P = x_1 x_2 = \frac{c}{a}.$$

Vận dụng định lí để giải toán là vấn đề rất hấp dẫn.

Trên Tạp chí T.HvT.T số 6 (204)/1994 thầy giáo Nguyễn Dễ đã viết về *"Sử dụng định lí Viét để giải một bài toán về bất đẳng thức"*. Trong bài viết này, tôi xin được trao đổi cùng bạn đọc về ứng dụng của định lí Viét trong việc giải một số bài toán về hàm số.

Xét các bài toán rất quen thuộc sau:

### Bài toán 1

*Cho parabol $(P)\ y = x^2$. Gọi $A$ và $B$ là hai điểm thuộc $(P)$ có hoành độ lần lượt là $-1; 2$. Viết phương trình đường thẳng $AB$.*

Đây là bài toán dễ, hầu hết học sinh và nhiều tài liệu toán đều cho lời giải sau:
$$\begin{cases} A \in (P) \\ x_A = -1 \end{cases} \Rightarrow y_A = (-1)^2 = 1. \quad \text{Vậy } A(-1; 1).$$
$$\begin{cases} B \in (P) \\ x_B = 2 \end{cases} \Rightarrow y_B = 2^2 = 4. \quad \text{Vậy } B(2; 4).$$

Phương trình đường thẳng $AB$ cần tìm có dạng $y = ax + b\ (AB)$:
$$\begin{cases} A \in (AB) \\ B \in (AB) \end{cases} \Leftrightarrow \begin{cases} 1 = -a + b \\ 4 = 2a + b \end{cases} \Leftrightarrow \begin{cases} -3a = -3 \\ 1 = -a + b \end{cases} \Leftrightarrow \begin{cases} a = 1 \\ b = 2. \end{cases}$$

Vậy phương trình đường thẳng $AB$ là $y = x + 2$.

Nếu suy nghĩ đến việc xử dụng định lí Viét ta có lời giải "đẹp" sau:

Phương trình đường thẳng $AB$ cần tìm có dạng: $y = ax + b\ (AB)$.

Phương trình xác định hoành độ giao điểm của $(AB)$ và $(P)$:
$$x^2 = ax + b \Leftrightarrow x^2 - ax - b = 0 \qquad (*)$$

$x_A = -1, x_B = 2$ là hai nghiệm của $(*)$.

Mặt khác theo hệ thức Viét ta có:
$$\begin{cases} x_A + x_B = a \\ x_A \cdot x_B = -b \end{cases}$$
do đó $a = 1, b = 2$.

Phương trình đường thẳng $AB$ là $y = x + 2$.

### Bài toán 2

*Cho parabol $y = \dfrac{x^2}{4}\ (P)$, $A$ là điểm trên $(P)$ có hoành độ là $2$. Tìm phương trình tiếp tuyến tại $A$ với $(P)$.*

Cũng như bài toán 1, hầu hết học sinh và nhiều tài liệu toán đều cho lời giải sau:
$$\begin{cases} A \in (P) \\ x_A = 2 \end{cases} \Rightarrow y_A = \frac{2^2}{4} = 1. \quad \text{Vậy } A(2; 1).$$

Phương trình đường thẳng cần tìm có dạng $y = ax + b\ (D)$.
$$A \in (D) \Leftrightarrow 1 = 2a + b \Leftrightarrow b = 1 - 2a.$$

Vậy $y = ax + 1 - 2a\ (D)$.

Phương trình xác định hoành độ giao điểm của $(D)$ và $(P)$ là:
$$\frac{1}{4} x^2 = ax + 1 - 2a \Leftrightarrow x^2 - 4ax - 4 + 8a = 0.$$
$$\Delta' = 4a^2 + 4 - 8a = 4(a - 1)^2.$$

$(D)$ tiếp xúc $(P) \Leftrightarrow \Delta' = 0 \Leftrightarrow 4(a - 1)^2 = 0 \Leftrightarrow a = 1$. Với $a = 1 \Rightarrow b = 1 - 2 \cdot 1 = -1$.

Phương trình đường thẳng cần tìm là $y = x - 1$.

Sau đây là lời giải nếu sử dụng hệ thức Viét.

Phương trình đường thẳng cần tìm có dạng $y = ax + b\ (D)$.

Phương trình xác định hoành độ giao điểm của $(D)$ và $(P)$:
$$\frac{x^2}{4} = ax + b \Leftrightarrow x^2 - 4ax - 4b = 0 \qquad (**)$$

$x = 2$ là nghiệm kép của $(**)$.

Mặt khác theo hệ thức Viét ta có:
$$\begin{cases} x_1 + x_2 = 4a \\ x_1 x_2 = -4b \end{cases}$$
với $x_1 = x_2 = 2$, do đó $a = 1, b = -1$.

Phương trình đường thẳng cần tìm là $y = x - 1$.

Các bạn hãy tìm thêm những bài toán tương tự, bài toán về hàm số mà ứng dụng định lí Viét cho lời giải ngắn gọn.
