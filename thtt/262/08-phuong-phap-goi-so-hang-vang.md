---
layout: thtt_article
title: "Phương pháp gọi số hạng vắng"
slug: "08-phuong-phap-goi-so-hang-vang"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Phạm Quốc Phong (GV trường PTTH Hồng Lĩnh, Hà Tĩnh)"
issue: 262
month: "04"
year: 1999
magazine_pages: "17–18"
pages: "17–18"
lang: vi
permalink: /thtt/262/08-phuong-phap-goi-so-hang-vang/
---

Bản chất khử dạng không xác định $\dfrac{0}{0}$ là làm xuất hiện nhân tử chung để:
- Hoặc là khử nhân tử chung đưa về dạng xác định.
- Hoặc là đưa giới hạn về các dạng giới hạn cơ bản, quen thuộc đã biết rõ kết quả hoặc cách giải.

Trong các bài tập khó, trong các đề thi tuyển vào các trường Đại học, các hạng tử cấu thành nhân tử chung thường thiếu vắng. Để giải quyết bài toán, điểm mấu chốt là khôi phục các hạng tử thiếu vắng đó. Việc khôi phục, gọi lại các hạng tử đó như thế nào, bằng cách nào đó là nội dung của bài viết này.

## 1. Nội dung phương pháp

Xin nêu 2 phương pháp để gọi số hạng vắng và trình bày thông qua các ví dụ.

### Phương pháp 1 (Phương pháp hệ số bất định)

**Thí dụ 1.** Tìm $A = \lim\limits_{x \to 1} F(x)$ với
$$F(x) = \frac{\sqrt{5 - x^3} - \sqrt[3]{x^2 + 7}}{x^2 - 1}.$$

**Lời giải.**
$$A = \lim_{x \to 1} \left(\frac{\sqrt{5 - x^3} - 2}{x^2 - 1} - \frac{\sqrt[3]{x^2 + 7} - 2}{x^2 - 1}\right).$$

Ta có:
$$\lim_{x \to 1} \frac{\sqrt{5 - x^3} - 2}{x^2 - 1} = \lim_{x \to 1} \frac{1 - x^3}{(x^2 - 1)(\sqrt{5 - x^3} + 2)} = \lim_{x \to 1} \frac{-(x^2 + x + 1)}{(x + 1)(\sqrt{5 - x^3} + 2)} = -\frac{3}{8}, \qquad (*)$$
$$\lim_{x \to 1} \frac{\sqrt[3]{x^2 + 7} - 2}{x^2 - 1} = \lim_{x \to 1} \frac{x^2 - 1}{(x^2 - 1)\left(\sqrt[3]{(x^2 + 7)^2} + 2\sqrt[3]{x^2 + 7} + 4\right)} = \lim_{x \to 1} \frac{1}{\sqrt[3]{(x^2 + 7)^2} + 2\sqrt[3]{x^2 + 7} + 4} = \frac{1}{12}. \qquad (**)$$

Từ $(*)$ và $(**)$ suy ra $A = -\dfrac{3}{8} - \dfrac{1}{12} = -\dfrac{11}{24}$ *(ghi chú: trong bản in tạp chí có lỗi đánh máy $\frac{1}{12} - \frac{3}{8} = -\frac{1}{6}$, thực tế $-\frac{3}{8} - \frac{1}{12} = -\frac{11}{24}$).*

Trong lời giải trên ta đã thêm bớt $2$ vào tử thức của $F(x)$. Ba câu hỏi đặt ra:
1. Tại sao phải có số $2$?
2. Tại sao lại là số $2$?
3. Tìm số $2$ như thế nào?

Trả lời 3 câu hỏi đó ta có phương pháp giải loại toán này. Trả lời câu hỏi 3: để tìm số $2$, ta đưa ra thuật toán gọi số hạng vắng:

- **Bước 1.** $\forall c \in \mathbb{R}$ ta có:
  $$\frac{\sqrt{5 - x^3} - c}{x^2 - 1} - \frac{\sqrt[3]{x^2 + 7} - c}{x^2 - 1}.$$
- **Bước 2.** Trong các số $c$ đó, ta tìm số $c$ sao cho $x^2 - 1$ cùng có nhân tử chung với $f_1(x) = \sqrt{5 - x^3} - c$ và $f_2(x) = \sqrt[3]{x^2 + 7} - c$. Điều đó xảy ra khi và chỉ khi $c$ là nghiệm của hệ:
  $$\begin{cases} f_1(\pm 1) = 0 \\ f_2(\pm 1) = 0 \end{cases} \iff \begin{cases} \left[\begin{array}{l} c = \sqrt{6} \\ c = 2 \end{array}\right. \\ c = 2 \end{cases} \iff c = 2.$$

Đáp số $c = 2$ là câu trả lời cho câu hỏi 1 và 2.

**Tổng quát:** Giả sử $F(x) = \dfrac{f(x)}{g(x)}$. Thuật toán tìm số hạng vắng trong bài toán tìm giới hạn dạng $\dfrac{0}{0}$ của hàm chứa căn thức gồm 2 bước:
- **Bước 1.** Phân tích $F(x) = \dfrac{f_1(x) + c}{g(x)} + \dfrac{f_2(x) - c}{g(x)}$.
- **Bước 2.** Tìm $c$. Gọi $x_1, x_2$ là nghiệm của $g(x) = 0$, khi đó $c$ là nghiệm của hệ:
  $$\left[\begin{array}{l} f_1(x_1) + c = 0 \\ f_1(x_2) + c = 0 \end{array}\right. \quad \text{và} \quad \left[\begin{array}{l} f_2(x_1) - c = 0 \\ f_2(x_2) - c = 0 \end{array}\right.$$

Với $c$ tìm được thì $\lim\limits_{x \to x_0} \dfrac{f_1(x) + c}{g(x)}$ và $\lim\limits_{x \to x_0} \dfrac{f_2(x) - c}{g(x)}$ hoặc là dạng xác định, hoặc là dạng quen thuộc. Việc tìm các giới hạn này đơn giản. Sau khi tìm được số $c$, trình bày lời giải như đã làm.

Ta thử áp dụng phương pháp trên để xét:

**Thí dụ 2** *(Đề thi tuyển sinh ĐHQG Hà Nội 1997).* Tìm $\lim\limits_{x \to 0} F(x)$ với
$$F(x) = \frac{2\sqrt{x + 1} - \sqrt[3]{8 - x}}{x}.$$

- **Bước 1.** Phân tích $F(x) = \dfrac{2\sqrt{x + 1} - c}{x} - \dfrac{\sqrt[3]{8 - x} - c}{x}$ với $c \in \mathbb{R}$.
- **Bước 2.** Tìm $c$: Nghiệm của mẫu thức là $x = 0 \implies c$ là nghiệm của hệ:
  $$\begin{cases} 2\sqrt{0 + 1} - c = 0 \\ \sqrt[3]{8 - 0} - c = 0 \end{cases} \iff c = 2.$$

Vậy:
$$\begin{aligned}
\lim_{x \to 0} F(x) &= 2\left(\lim_{x \to 0} \frac{\sqrt{1 + x} - 1}{x} - \lim_{x \to 0} \frac{\sqrt[3]{1 - x/8} - 1}{x}\right) \\
&= 2\left(\lim_{x \to 0} \frac{1}{\sqrt{1 + x} + 1} + \lim_{x \to 0} \frac{1/8}{\sqrt[3]{(1 - x/8)^2} + \sqrt[3]{1 - x/8} + 1}\right) \\
&= 2\left(\frac{1}{2} + \frac{1}{24}\right) = \frac{13}{12}.
\end{aligned}$$
Đáp số: $A = \dfrac{13}{12}$.

Trong phương pháp 1 nhân tử chung được khử để đưa giới hạn về dạng xác định hoặc dạng quen thuộc.

**Chú ý.** Bằng cách đặt ẩn phụ $t = \sqrt[n]{1 + ax}$, dễ dàng chứng minh:
$$\lim_{x \to 0} \frac{\sqrt[n]{1 + ax} - 1}{x} = \frac{a}{n}. \qquad (*)$$

### Phương pháp 2

**Thí dụ 3.** Tìm $\lim\limits_{x \to 0} F(x)$ với
$$F(x) = \frac{(x^2 + 1998)\sqrt[7]{1 - 2x} - 1998}{x}.$$

**Giải.**
$$F(x) = (x^2 + 1998)\frac{\sqrt[7]{1 - 2x} - 1}{x} + x$$
$$\implies A = \lim_{x \to 0} (x^2 + 1998)\frac{\sqrt[7]{1 - 2x} - 1}{x} + \lim_{x \to 0} x = -\frac{3996}{7}.$$

Trong thí dụ trên ta đã thêm bớt $P(x) = x^2 + 1998$ vào tử thức làm xuất hiện dạng $\dfrac{\sqrt[n]{1 + ax} - 1}{x}$, đây là điểm mấu chốt của lời giải.

Như vậy ta có **phương pháp 2**: Để tìm $\lim\limits_{x \to 0} F(x)$ ta thêm bớt $P(x)$ vào $f(x)$ làm xuất hiện dạng $\dfrac{\sqrt[n]{1 + ax} - 1}{x}$. Hạng tử vắng ở đây là $P(x)$ đã "xưng danh" trong biểu thức giới hạn. Nhân tử chung trong phương pháp này không giản ước. Khi tìm giới hạn thì $\lim P(x)$ là một số xác định.

**Thí dụ 4.** Tìm
$$\lim_{x \to 0} \frac{\sqrt{1 + x}\sqrt[3]{1 + x/2}\sqrt[4]{1 + x/3} - \sqrt[4]{1 - x}}{(3/2)\sqrt{4 + x} - \sqrt[3]{8 - x} - \sqrt[4]{1 + x}}.$$

**Giải.** Gọi tử thức là $T$, mẫu thức là $M$ ta có:
$$\begin{aligned}
T &= \sqrt{1 + x}\sqrt[3]{1 + x/2}\sqrt[4]{1 + x/3} - \sqrt[3]{1 + x/2}\sqrt[4]{1 + x/3} \\
&\quad + \sqrt[3]{1 + x/2}\sqrt[4]{1 + x/3} - \sqrt[4]{1 + x/3} + \sqrt[4]{1 + x/3} - 1 - \sqrt[4]{1 - x} + 1 \\
&= \sqrt[3]{1 + x/2}\sqrt[4]{1 + x/3}(\sqrt{1 + x} - 1) + \sqrt[4]{1 + x/3}\left(\sqrt[3]{1 + x/2} - 1\right) + \left(\sqrt[4]{1 + x/3} - 1\right) - \left(\sqrt[4]{1 - x} - 1\right).
\end{aligned}$$

Áp dụng công thức $(*)$ ta có:
$$\lim_{x \to 0} \frac{T}{x} = \frac{1}{1 \cdot 2} + \frac{1}{2 \cdot 3} + \frac{1}{3 \cdot 4} + \frac{1}{4} = 1.$$

$$M = \frac{3}{2} \cdot 2\sqrt{1 + x/4} - 2\sqrt[3]{1 - x/8} - \sqrt[4]{1 + x} = 3(\sqrt{1 + x/4} - 1) - 2\left(\sqrt[3]{1 - x/8} - 1\right) - \left(\sqrt[4]{1 + x} - 1\right).$$

Cũng áp dụng $(*)$ ta có:
$$\lim_{x \to 0} \frac{M}{x} = \frac{3}{8} + \frac{2}{24} - \frac{1}{4} = \frac{5}{24}.$$

Cuối cùng:
$$A = \lim_{x \to 0} \frac{T}{M} = \lim_{x \to 0} \frac{T/x}{M/x} = \frac{24}{5}.$$
Đáp số: $A = \dfrac{24}{5}$.

## Bài tập

Bây giờ, xin các bạn hãy dùng các phương pháp đã trình bày ở trên để giải một số bài tập sau:

**Bài 1.** Tìm $\lim\limits_{x \to 7} \dfrac{\sqrt{x + 2} - \sqrt[3]{x + 20}}{\sqrt[4]{x + 9} - 2}$. *(Hướng dẫn: Đặt $x = y + 7$.)*

**Bài 2.** Tìm $\lim\limits_{x \to +\infty} \left[\sqrt[3]{x^3 + 3x^2} - \sqrt{x^2 - 2x}\right]$. *(Hướng dẫn: Đặt $x = \dfrac{1}{y}$.)*

**Bài 3.** Tìm $\lim\limits_{x \to 0} \dfrac{\sqrt{\cos x} - \sqrt[3]{\cos x}}{\sin^2 x}$. *(Hướng dẫn: Đặt $\sin^2 x = y$.)*

**Bài 4.** Tìm $\lim\limits_{x \to 0} \dfrac{F(x)}{G(x)}$ với
$$F(x) = \sqrt[1 \cdot 2]{1 + 2\operatorname{tg} x} \cdot \sqrt[2 \cdot 3]{1 + 3\operatorname{tg} x} \cdots \sqrt[99 \cdot 100]{1 + 100\operatorname{tg} x} - \sqrt[100]{1 - \operatorname{tg} x}$$
và
$$G(x) = \frac{3}{2}\sqrt{4 + \operatorname{tg} x} - \sqrt[3]{8 - \operatorname{tg} x} - \sqrt[4]{1 + \operatorname{tg} x}.$$
*(Hướng dẫn: Đặt $\operatorname{tg} x = y$.)*

Chúc các bạn thành công ở kì thi tới!
