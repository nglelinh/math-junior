---
layout: thtt_article
title: "Bình luận về đề thi Đại học"
slug: "02-binh-luan-ve-de-thi-dai-hoc"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Anh Dũng (Hà Nội)"
issue: 349
month: "07"
year: 2006
magazine_pages: "3–4"
pages: "3–4"
lang: vi
permalink: /thtt/349/02-binh-luan-ve-de-thi-dai-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/349/photos/banner-binh-luan-dh.webp' | relative_url }}" alt="Bình luận về đề thi Đại học">
</figure>

*LTS. Đề thi tuyển sinh Đại học môn Toán khối A năm 2006 gồm các câu cơ bản bám sát chương trình phổ thông cùng một số câu phân loại thí sinh. Bài viết dưới đây bình luận các câu Đại số tiêu biểu, nêu nhận xét về định hướng phương pháp giải chung kèm hệ thống bài luyện tập.*

### Câu 2.2

*Giải hệ phương trình*

$$\begin{cases} x + y - \sqrt{xy} = 3 & (1) \\ \sqrt{x + 1} + \sqrt{y + 1} = 4 & (2) \end{cases} \qquad (x, y \in \mathbb{R}).$$

**Lời giải.** Từ $(1)$ phải có $xy \ge 0$. Nếu $x < 0$ hoặc $y < 0$ thì cả hai đều âm, khi đó vế trái của $(1)$ âm, không thỏa mãn. Đặt $S = x + y$, $P = xy$ ($S, P \ge 0$).

- Từ $(1)$ suy ra $S - \sqrt{P} = 3 \quad (3)$.
- Bình phương hai vế của $(2)$:

$$x + y + 2\sqrt{xy + x + y + 1} = 16 \Rightarrow S + 2\sqrt{P + S + 1} = 14 \qquad (4).$$

Giải hệ $(3)$ và $(4)$ (chú ý $S, P \ge 0$) thu được $S = 6$, $P = 9$.

Khi đó $x, y$ là nghiệm của phương trình $t^2 - 6t + 9 = 0$, cho nghiệm duy nhất $(x; y) = (3; 3)$.

**Nhận xét.** Khi giải hệ đối xứng loại I đối với hai ẩn $x, y$, ta đặt $S = x + y$, $P = xy$ với điều kiện $S^2 - 4P \ge 0$.

- **Bài luyện tập 1.** Giải hệ phương trình
  $$\begin{cases} x + y - xy = 1 \\ \dfrac{1}{x^2} + \dfrac{1}{y^2} = \dfrac{3}{2}. \end{cases}$$

- **Bài luyện tập 2.** Giả sử $x, y, z$ là nghiệm của hệ phương trình
  $$\begin{cases} xy + yz + zx = 1 \\ x^2 + y^2 + z^2 = 2. \end{cases}$$
  Chứng minh rằng $-\dfrac{4}{3} \le x, y, z \le \dfrac{4}{3}$.

### Câu 4.2

*Cho hai số thực $x \neq 0, y \neq 0$ thay đổi và thỏa mãn $(x + y)xy = x^2 + y^2 - xy$. Tìm giá trị lớn nhất của biểu thức $A = \dfrac{1}{x^3} + \dfrac{1}{y^3}$.*

**Lời giải.**

*Cách 1.* Đặt $S = x + y$, $P = xy$ với điều kiện $S^2 - 4P \ge 0$. Do $(x + y)xy = x^2 + y^2 - xy > 0$ nên $x + y$ và $xy$ cùng dấu. Dùng giả thiết:

$$A = \frac{(x + y)(x^2 + y^2 - xy)}{x^3 y^3} = \left(\frac{x + y}{xy}\right)^2 \Rightarrow S = \sqrt{A} \cdot P \qquad (1).$$

Mặt khác, từ giả thiết suy ra $SP = S^2 - 3P \quad (2)$. Từ $(1)$ và $(2)$ tính được:

$$P = \frac{3}{A - \sqrt{A}}, \qquad S = \frac{3\sqrt{A}}{A - \sqrt{A}}.$$

Giải bất phương trình $S^2 - 4P \ge 0$ ta được $A \le 16$. Vậy $\max A = 16$, đạt được khi $x = y = \dfrac{1}{2}$.

*Cách 2.* Đặt $x = ty$. Thay vào $(x + y)xy = x^2 + y^2 - xy$ thu được $(t + 1)ty^3 = (t^2 - t + 1)y^2$, do đó:

$$y = \frac{t^2 - t + 1}{t^2 + t}, \qquad x = ty = \frac{t^2 - t + 1}{t + 1}.$$

Từ đó tính được

$$A = \left(\frac{1}{x} + \frac{1}{y}\right)^2 = \left(\frac{t^2 + 2t + 1}{t^2 - t + 1}\right)^2.$$

Đặt $\dfrac{t^2 + 2t + 1}{t^2 - t + 1} = m$, đưa về phương trình bậc hai ẩn $t$. Từ điều kiện có nghiệm tìm được tập giá trị của $m$, suy ra $A \le 16$.

**Nhận xét.**
1. Với bài toán dạng *"Cho $x, y$ thỏa mãn $f(x, y) = 0$. Tìm GTLN, GTNN của $A = g(x, y)$"*, ta đưa về tìm $A$ để hệ $\begin{cases} f(x, y) = 0 \\ g(x, y) = A \end{cases}$ có nghiệm, từ đó tìm tập giá trị của $A$.
2. Với bài toán có $f(x, y) = g(x, y)$ đều đẳng cấp theo $x, y$: thử trực tiếp $y = 0$; khi $y \neq 0$, đặt $x = ty$ để biểu diễn $x, y$ và $A$ theo $t$.

- **Bài luyện tập 3.** Tìm GTLN và GTNN của biểu thức $A = x^2 - 3xy - 2y^2$, trong đó $x, y$ là hai số thực thỏa mãn $x^2 + xy + y^2 = 1$ *(lưu ý: bản in ghi thiếu vế phải của đẳng thức giả thiết)*.
- **Bài luyện tập 4.** Cho hai số thực $x \neq 0, y \neq 0$ thỏa mãn $x^2 + y^2 = x^2 y + y^2 x$. Tìm GTLN, GTNN của biểu thức $A = \dfrac{2}{x} + \dfrac{1}{y}$.

### Câu Va.2

*Tìm hệ số của số hạng chứa $x^{26}$ trong khai triển nhị thức Newton của $\left(\dfrac{1}{x^4} + x^7\right)^n$, biết rằng $C_{2n+1}^1 + C_{2n+1}^2 + \dots + C_{2n+1}^n = 2^{20} - 1$ ($n \in \mathbb{N}^*$, $C_n^k$ là số tổ hợp chập $k$ của $n$ phần tử).*

**Lời giải.** Dùng $C_n^k = C_n^{n-k}$ ta có $C_{2n+1}^1 = C_{2n+1}^{2n}$, $C_{2n+1}^2 = C_{2n+1}^{2n-1}$, $\dots$, $C_{2n+1}^n = C_{2n+1}^{n+1}$. Suy ra:

$$2(2^{20} - 1) = C_{2n+1}^1 + C_{2n+1}^2 + \dots + C_{2n+1}^{2n} \Rightarrow 2^{21} = (1 + 1)^{2n+1} \Rightarrow n = 10.$$

Khi đó:

$$\left(\frac{1}{x^4} + x^7\right)^{10} = \sum_{k=0}^{10} C_{10}^k \left(\frac{1}{x^4}\right)^{10-k} x^{7k} = \sum_{k=0}^{10} C_{10}^k x^{11k - 40}.$$

Số hạng chứa $x^{26}$ ứng với $11k - 40 = 26 \Leftrightarrow k = 6$. Vậy hệ số cần tìm là $C_{10}^6 = 210$.

**Nhận xét.** Để tìm hệ số của $x^q$ trong khai triển $P(x) = (ax^m + bx^k)^n$ ($m, k, q \in \mathbb{Z}$, $n \in \mathbb{N}^*$), viết $P(x) = \sum_{i=0}^{n} C_n^i a^{n-i} b^i x^{mn - mi + ki}$, giải $mn - mi + ki = q$ để tìm $i$, rồi suy ra hệ số $C_n^i a^{n-i} b^i$.

- **Bài luyện tập 5.** Khi khai triển $P(x) = \left(x^3 + \dfrac{1}{2x^2}\right)^n = a_0 x^{3n} + a_1 x^{3n-5} + a_2 x^{3n-10} + \dots$, biết ba hệ số đầu $a_0, a_1, a_2$ lập thành một cấp số cộng. Tính $n$ và hệ số của số hạng chứa $x^4$.
- **Bài luyện tập 6.** Tìm hệ số không chứa $x$ trong khai triển nhị thức Newton của $\left(3x^2 + \dfrac{2}{x}\right)^n$, biết $C_n^0 + C_n^1 + C_n^2 = 121$ ($n \in \mathbb{N}^*$).
