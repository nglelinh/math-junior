---
layout: thtt_article
title: "Trao đổi thêm về điểm rơi trong bài toán chứng minh bất đẳng thức và bài toán cực trị"
slug: "04-trao-doi-them-ve-diem-roi-bat-dang-thuc-va-cuc-tri"
section: "Bạn đọc tìm tòi"
author: "Phan Thị Bạch Hường (GV THCS Cao Xuân Huy, Diễn Châu, Nghệ An)"
issue: 549
month: 3
year: 2023
magazine_pages: "9–10"
pages: "9–10"
lang: vi
permalink: /thtt/549/04-trao-doi-them-ve-diem-roi-bat-dang-thuc-va-cuc-tri/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Điểm rơi trong các bài toán bất đẳng thức, cực trị là mấu chốt cho cách tìm lời giải cho bài toán đó. Việc dự đoán điểm rơi đúng khi nó thỏa mãn yêu cầu bài ra. Có nhiều bài toán từ giả thiết ta đã dự đoán được điểm rơi một cách dễ dàng và sử dụng điểm rơi đó như thế nào để xử lý bài toán cũng là "mẹo" của người giải toán. Sau đây chúng tôi xin đưa ra một số bài toán xử lý điểm rơi theo một khía cạnh mà khi giải toán chúng tôi đã vận dụng được.

**Bài 1 (Bài T3/529 – Tạp chí TH&TT).** *Cho $x \ge 1$; $y \ge 2$; $z \ge 3$. Chứng minh*
$$x^2 + y^2 + z^2 + xy + yz + zx + 25 \ge 7x + 8y + 9z.$$

**Phân tích.** Dự đoán điểm rơi tại $x = 1$; $y = 2$; $z = 3$ nên các bất đẳng thức nhỏ có thể vận dụng là:
$$x - 1 \ge 0;\quad y - 2 \ge 0;\quad z - 3 \ge 0.$$
Từ các bất đẳng thức này ta có thể tạo ra các bất đẳng thức dạng tích, thương khác như
$$(x - 1)(y - 2) \ge 0;\quad (x - 1)(z - 3) \ge 0;\quad (x - 1)^2 \ge 0\dots$$
Trong bài toán trên để có 25 ta phải dựa vào các bất đẳng thức tích nào để tổng lại xuất hiện số 25. Từ đó ta lập được bất đẳng thức sau thông qua tổng các bất đẳng thức trên:
$$(x - 1)^2 + (y - 2)^2 + (z - 3)^2 + (x - 1)(y - 2) + (x - 1)(z - 3) + (y - 2)(z - 3) \ge 0$$
hay $x^2 + y^2 + z^2 + xy + yz + zx + 25 \ge 7x + 8y + 9z$.

**Bài 2.** *Cho $a$, $b$, $c$ không âm và $a + b + c = 1$. Tìm giá trị nhỏ nhất của biểu thức*
$$P = \sqrt{a^2 + a} + \sqrt{b^2 + b} + \sqrt{c^2 + c}.$$

**Phân tích.** Từ giả thiết ta có $0 \le a \le 1$; $0 \le b \le 1$; $0 \le c \le 1$ nên các bất đẳng thức được vận dụng là: $a^2 \le a$; $b^2 \le b$; $c^2 \le c$. Suy ra:
$$P \ge \sqrt{a^2 + a^2} + \sqrt{b^2 + b^2} + \sqrt{c^2 + c^2} \Leftrightarrow P \ge \sqrt{2}(a + b + c) \text{ hay } P \ge \sqrt{2}.$$

**Bài 3 (Đề thi vào lớp 10 THPT tỉnh Hà Tĩnh).** *Cho các số thực không âm $a$, $b$, $c$ thoả mãn $a + b + c = 2021$. Tìm giá trị nhỏ nhất của biểu thức $P = \sqrt{a + b} + \sqrt{b + c} + \sqrt{c + a}$.*

**Phân tích.** Bài toán này có nhiều cách giải nhưng ở đây tôi muốn đưa ra một hướng tìm lời giải cho bài toán từ điểm rơi.

Ta dự đoán điểm rơi tại $a = b = 0$, $c = 2021$ (hoặc các hoán vị của $a$, $b$, $c$). Từ giả thiết ta có $0 \le a + b \le 2021$; $0 \le b + c \le 2021$; $0 \le c + a \le 2021$.

Khi đó ta đánh giá được:
$$0 \le \sqrt{a + b} \le \sqrt{2021};\quad 0 \le \sqrt{a + c} \le \sqrt{2021};\quad 0 \le \sqrt{b + c} \le \sqrt{2021}.$$
Nên ta có:
$$\begin{cases} \sqrt{a + b}(\sqrt{a + b} - \sqrt{2021}) \le 0 \\ \sqrt{a + c}(\sqrt{a + c} - \sqrt{2021}) \le 0 \\ \sqrt{b + c}(\sqrt{b + c} - \sqrt{2021}) \le 0 \end{cases} \text{ hay } \begin{cases} \sqrt{a + b} \ge \dfrac{a + b}{\sqrt{2021} } \\ \sqrt{a + c} \ge \dfrac{a + c}{\sqrt{2021} } \\ \sqrt{b + c} \ge \dfrac{b + c}{\sqrt{2021} }. \end{cases}$$
Do đó $P = \sqrt{a + b} + \sqrt{b + c} + \sqrt{c + a} \ge \dfrac{2(a + b + c)}{\sqrt{2021} }$, mà $a + b + c = 2021$ nên $P \ge 2\sqrt{2021}$.

Dấu "=" xảy ra khi $a = b = 0$, $c = 2021$. Vậy $\min P = 2\sqrt{2021}$ khi $a = b = 0$, $c = 2021$.

Từ cách giải bài toán trên ta liên hệ đến các bài toán tương tự có chứa căn sau:

**Bài 4.** *Cho $a$, $b$, $c$ không âm thỏa mãn $a + b + c = 1$. Tìm giá trị nhỏ nhất của biểu thức:*
$$A = \sqrt{3a + 1} + \sqrt{3b + 1} + \sqrt{3c + 1}.$$

**Phân tích.** Tương tự bài toán trên ta dự đoán điểm rơi tại $a = b = 0$ và $c = 1$. Từ giả thiết ta có $0 \le a \le 1$; $0 \le b \le 1$; $0 \le c \le 1$.

Khi đó ta có đánh giá sau: $1 \le \sqrt{3a + 1} \le 2$; $1 \le \sqrt{3b + 1} \le 2$; $1 \le \sqrt{3c + 1} \le 2$. Do đó:
$$\begin{cases} (\sqrt{3a + 1} - 1)(\sqrt{3a + 1} - 2) \le 0 \\ (\sqrt{3b + 1} - 1)(\sqrt{3b + 1} - 2) \le 0 \\ (\sqrt{3c + 1} - 1)(\sqrt{3c + 1} - 2) \le 0 \end{cases} \text{ hay } \begin{cases} 3\sqrt{3a + 1} \ge 3a + 3 \\ 3\sqrt{3b + 1} \ge 3b + 3 \\ 3\sqrt{3c + 1} \ge 3c + 3 \end{cases} \Rightarrow 3A \ge 3(a + b + c) + 9.$$
Do đó $A \ge 4$ (do $a + b + c = 1$). Dấu "=" xảy ra khi $a = b = 0$ và $c = 1$. Vậy $\min A = 4$ khi $a = b = 0$ và $c = 1$.

**Bài 5.** *Cho $a$, $b$, $c$ không âm và $a + b + c = 1$. Tìm giá trị nhỏ nhất của biểu thức sau:*
$$A = \sqrt{5a + 4} + \sqrt{5b + 4} + \sqrt{5c + 4}.$$

**Phân tích.** Tương tự bài 4 ta xét $(\sqrt{5a + 4} - 2)(\sqrt{5a + 4} - 3) \le 0$ hay $\sqrt{5a + 4} \ge a + 2$, từ đó ta có:
$$A = \sqrt{5a + 4} + \sqrt{5b + 4} + \sqrt{5c + 4} \ge (a + 2) + (b + 2) + (c + 2) = a + b + c + 6.$$
Do đó $A \ge 7$ (vì $a + b + c = 1$). Dấu "=" xảy ra khi $a = b = 0$, $c = 1$. Vậy $\min A = 7$ khi $a = b = 0$, $c = 1$.

**Bài 6.** *Cho $x$, $y$, $z$ không âm, $x + y + z = 5$. Tìm giá trị nhỏ nhất của biểu thức:*
$$A = \sqrt{x + 1} + \sqrt{2y + 1} + \sqrt{3z + 1}.$$

**Phân tích.** Dự đoán điểm rơi $x = 5$, $y = 0$, $z = 0$. Từ giả thiết ta có $0 \le x \le 5$; $0 \le y \le 5$; $0 \le z \le 5$. Ta có:
$$\begin{cases} (\sqrt{x + 1} - 1)(\sqrt{x + 1} - \sqrt{6}) \le 0 \\ (\sqrt{2y + 1} - 1)(\sqrt{2y + 1} - \sqrt{11}) \le 0 \\ (\sqrt{3z + 1} - 1)(\sqrt{3z + 1} - 4) \le 0 \end{cases} \text{ hay } \begin{cases} \sqrt{x + 1} \ge \dfrac{x}{1 + \sqrt{6} } + 1 \\ \sqrt{2y + 1} \ge \dfrac{2y}{1 + \sqrt{11} } + 1 \\ \sqrt{3z + 1} \ge \dfrac{3z}{5} + 1. \end{cases}$$
Suy ra:
$$A \ge \frac{1}{1 + \sqrt{6} }(x + y + z) + \left(\frac{2}{1 + \sqrt{11} } - \frac{1}{1 + \sqrt{6} }\right)y + \left(\frac{3}{5} - \frac{1}{1 + \sqrt{6} }\right)z + 3 \ge \frac{1}{1 + \sqrt{6} }(x + y + z) + 3$$
hay $A \ge \dfrac{5}{1 + \sqrt{6} } + 3 \Leftrightarrow A \ge 2 + \sqrt{6}$ (do $x + y + z = 5$ và $y \ge 0$; $z \ge 0$).

Dấu "=" xảy ra khi $x = 5$, $y = z = 0$. Vậy $\min A = 2 + \sqrt{6}$ khi $x = 5$, $y = z = 0$.

Tương tự các bạn hãy giải bài tập sau:

**Bài 7.** Cho $x$, $y$, $z$ không âm và $x + y + z = 4$. Tìm $\min$ của $A = \sqrt{2x + 1} + \sqrt{3y + 1} + \sqrt{4z + 1}$.
