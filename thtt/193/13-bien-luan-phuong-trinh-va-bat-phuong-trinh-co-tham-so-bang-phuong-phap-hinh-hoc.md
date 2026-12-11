---
layout: thtt_article
title: "Biện luận phương trình và bất phương trình có tham số bằng phương pháp hình học"
slug: "13-bien-luan-phuong-trinh-va-bat-phuong-trinh-co-tham-so-bang-phuong-phap-hinh-hoc"
section: "Ôn tập trong ngày hè"
author: "Phan Huy Khải"
issue: 193
month: "7"
year: 1993
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/193/13-bien-luan-phuong-trinh-va-bat-phuong-trinh-co-tham-so-bang-phuong-phap-hinh-hoc/
---

Có nhiều cách để giải các bài toán định tính về phương trình và bất phương trình có tham số như các phương pháp điều kiện cần và đủ, tam thức bậc hai, giá trị lớn và nhỏ nhất,... Trong bài này chúng tôi giới thiệu một phương pháp độc đáo để biện luận các phương trình và bất phương trình có tham số: *phương pháp hình học và đồ thị*. Dựa vào các đặc trưng mang tính hình học của bài toán như phương trình đường thẳng, đường tròn, các biểu diễn hình học của tập hợp nghiệm các phương trình, bất phương trình mà tìm ra lời giải thích hợp cho bài toán. Chúng ta hãy làm quen với phương pháp này qua một số bài toán cụ thể dưới đây.

## Bài toán 1

Biện luận theo $m$ số nghiệm của phương trình sau:

$$\sqrt{4 - x^2} = mx + 2 - m. \tag{1}$$

**Giải:** Ta biết rằng số nghiệm của $(1)$ chính là số giao điểm của hai đường $y = \sqrt{4 - x^2}$ và $y = mx + 2 - m$. Vì $y = \sqrt{4 - x^2} \iff x^2 + y^2 = 4,\; y \ge 0$, nên đồ thị của $y = \sqrt{4 - x^2}$ là nửa đường tròn (phần nằm trên trục hoành) tâm tại gốc tọa độ, bán kính bằng $2$. Còn $y = mx + 2 - m$ là một họ đường thẳng luôn đi qua điểm cố định $A(1, 2)$ với mọi $m$. Ta nhận thấy có hai tiếp tuyến với đường tròn kẻ từ $A$: đường thẳng $y = 2$ song song với trục hoành và tiếp tuyến $AD$ (xem Hình 1). Gọi $B(-2, 0)$ và $C(2, 0)$ là hai đầu mút của đường kính $BOC$. Giả sử $m_1, m_2, m_3, m_4$ tương ứng là các hệ số góc của các đường thẳng $AC, AD, AB, AE$ thì dễ dàng thấy:

$$m_1 = -\tan\widehat{ACO} = -2; \qquad m_2 = -\tan\widehat{DCO} = -\tan\widehat{EAD} = -\tan(2\widehat{OAE}) = -\frac{4}{3}$$

(vì $\tan\widehat{OAE} = 2$); $m_3 = \tan\widehat{ABO} = \dfrac{2}{3}$; còn $m_4 = 0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/193/figures/fig-09-h1-bai-toan-1.svg' | relative_url }}" alt="Hình 1 — Nửa đường tròn và họ đường thẳng qua A(1, 2)">
  <figcaption>Hình 1</figcaption>
</figure>

Từ đó suy ra:

1. $(1)$ có $2$ nghiệm khi $0 < m \le \dfrac{2}{3}$ hoặc $-2 \le m < -\dfrac{4}{3}$.
2. $(1)$ có $1$ nghiệm khi $m > \dfrac{2}{3}$ hoặc $m < -2$ hoặc $m = 0$ hoặc $m = -\dfrac{4}{3}$.
3. $(1)$ vô nghiệm khi $-\dfrac{4}{3} < m < 0$.

---

## Bài toán 2

Biện luận số nghiệm của hệ phương trình sau theo $a$:

$$\begin{cases} x^2 + y^2 = 9 & (2) \\ (ay + x)(x - a\sqrt{3}) = 0. & (3) \end{cases}$$

**Giải:** Dễ thấy $(2)$ biểu diễn đường tròn tâm tại gốc tọa độ, bán kính $3$, còn $(3)$ biểu diễn hai đường thẳng $x = a\sqrt{3}$ và $y = -\dfrac{1}{a}x$ (nếu $a \ne 0$). Số nghiệm của hệ $(2), (3)$ chính là số giao điểm của $2$ đường thẳng với đường tròn. Ta chỉ cần xét khi $a > 0$ (vì khi $a < 0$ ta có kết quả tương tự, còn khi $a = 0$ thì $(3) \iff x = 0$ và lúc đó $(2), (3)$ có $2$ nghiệm). Ta xét xem khi nào $x = a\sqrt{3}$, $y = -\dfrac{1}{a}x$ và đường tròn đồng qui. Gọi $(x_0, y_0)$ là điểm đồng qui thì ta có

$$x_0^2 + y_0^2 = 9; \qquad x_0 = a\sqrt{3} \quad \text{và} \quad y_0 = -\frac{1}{a}x_0,$$

và do $a > 0$ nên suy ra $a = \sqrt{2}$. Từ đó số giao điểm của hai đường thẳng trên với đường tròn $(2)$ được mô tả trong Hình 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/193/figures/fig-10-h2-bai-toan-2.svg' | relative_url }}" alt="Hình 2 — Vị trí tương đối của đường tròn và hai đường thẳng">
  <figcaption>Hình 2</figcaption>
</figure>

Vậy ta đi đến kết luận:

1. Hệ $(2), (3)$ có $4$ nghiệm khi $0 < |a| < \sqrt{3}$ và $|a| \ne \sqrt{2}$.
2. Hệ $(2), (3)$ có $3$ nghiệm khi $|a| = \sqrt{3}$ hoặc $|a| = \sqrt{2}$.
3. Hệ $(2), (3)$ có $2$ nghiệm khi $a = 0$ hoặc $|a| > \sqrt{3}$.

---

## Bài toán 3

Tìm $m$ để bất phương trình sau đúng với mọi $-4 \le x \le 6$:

$$\sqrt{(4 + x)(6 - x)} \le x^2 - 2x + m. \tag{4}$$

**Giải:** Đặt $y = \sqrt{(4 + x)(6 - x)}$, thì ta có $y \ge 0$ và $(x - 1)^2 + y^2 = 25$. Vậy đồ thị của hàm số $y = \sqrt{(4 + x)(6 - x)}$ là nửa đường tròn (phần nằm trên trục hoành) tâm tại điểm $O_1(1, 0)$ và bán kính $5$. Còn $y = x^2 - 2x + m$ là parabol luôn có cực tiểu nằm trên đường $x = 1$ (xem Hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/193/figures/fig-11-h3-bai-toan-3.svg' | relative_url }}" alt="Hình 3 — Nửa đường tròn và parabol y = x^2 - 2x + m">
  <figcaption>Hình 3</figcaption>
</figure>

Để $(4)$ đúng với mọi $-4 \le x \le 6$, thì parabol $y = x^2 - 2x + m$ luôn luôn phải nằm trên nửa đường tròn, tức là khi đỉnh của parabol ở trên đường thẳng $x = 1$, phải nằm trên điểm $M(1, 5)$. Từ đó ta có:

$$-\frac{\Delta}{4a} \ge 5 \iff m - 1 \ge 5 \iff m \ge 6.$$

Vậy giá trị của $m$ cần tìm là $m \ge 6$.

---

## Bài toán 4

Trên mặt phẳng tọa độ cho hai điểm $A(0, 9)$ và $B(3, 6)$. Xét hệ bất phương trình:

$$\begin{cases} 2x - y + a \le 0 & (5) \\ 6x + 3y + 5a \ge 0. & (6) \end{cases}$$

Gọi $\Omega_a$ là tập hợp nghiệm của hệ $(5), (6)$.

1. Tìm $a$ để cả đoạn $AB$ nằm trong $\Omega_a$.
2. Tìm $a$ để $AB$ có ít nhất một điểm chung với $\Omega_a$.

**Giải:** Gọi $\Omega_0$ có dạng như Hình 4. Ta nói rằng $\Omega_0$ là «hình nón» có đỉnh là gốc tọa độ. Từ $(5), (6)$ suy ra các tập hợp $\Omega_a$ đồng dạng (và bằng nhau theo phép tịnh tiến) với nhau với mọi $a$. Ta tìm xem khi $a$ thay đổi thì các đỉnh của $\Omega_a$ nằm trên đường nào. Dễ thấy đỉnh $(x, y)$ của $\Omega_a$ là nghiệm của hệ:

$$\begin{cases} 2x - y + a = 0 \\ 6x + 3y + 5a = 0. \end{cases}$$

Từ đó ta có $x = -\dfrac{2a}{3};\; y = -\dfrac{a}{3}$. Vậy các đỉnh của $\Omega_a$ nằm trên đường thẳng $y = \dfrac{x}{2}$. Khi $a > 0$, thì nó nằm trên tia $Ot'$, còn khi $a < 0$ thì nằm trên tia $Ot$ (xem Hình 5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/193/figures/fig-12-h4-bai-toan-4-omega0.svg' | relative_url }}" alt="Hình 4 — Miền nón Omega_0">
  <figcaption>Hình 4</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/193/figures/fig-13-h5-bai-toan-4-quytich.svg' | relative_url }}" alt="Hình 5 — Quỹ tích đỉnh các miền Omega_a và đoạn AB">
  <figcaption>Hình 5</figcaption>
</figure>

Từ đó ta thấy ngay để $AB \subset \Omega_a$ thì hoặc là cạnh $2x - y + a = 0$ phải đi qua $B(3, 6)$, tức là $a = 0$; hoặc là cạnh $6x + 3y + 5a = 0$ phải đi qua $A(0, 9)$, tức là $a = -\dfrac{27}{5}$.

Vị trí cuối cùng ở bên phải mà $\Omega_a$ còn cắt $AB$ là cạnh $6x + 3y + 5a = 0$ phải đi qua $B(3, 6)$, tức là $a = -\dfrac{36}{5}$. Vị trí cuối cùng ở bên trái mà $\Omega_a$ còn cắt $AB$ là cạnh $2x - y + a = 0$ phải đi qua $A(0, 9)$, tức là $a = 9$.

Vậy để $AB$ có ít nhất một điểm chung với $\Omega_a$ điều kiện là $-\dfrac{36}{5} \le a \le 9$, còn để $AB$ nằm trọn trong $\Omega_a$ thì phải có $-\dfrac{27}{5} \le a \le 0$.

---

## Bài toán 5

Cho $a, b, c > 0$ và $\sqrt{a} + \sqrt{b} + \sqrt{c} = \dfrac{\sqrt{3}}{2}$. Chứng minh rằng hệ phương trình sau có nghiệm duy nhất:

$$\begin{cases} \sqrt{y - a} + \sqrt{z - a} = 1 \\ \sqrt{z - b} + \sqrt{x - b} = 1 \\ \sqrt{x - c} + \sqrt{y - c} = 1. \end{cases}$$

**Giải:** Xét tam giác đều $ABC$ có cạnh bằng $1$. Áp dụng kết quả quen biết sau đây trong hình học phẳng: *«Nếu $M$ là một điểm bất kì trong tam giác đều, thì tổng các khoảng cách từ $M$ xuống ba cạnh tam giác bằng chiều cao của nó».*

Đường thẳng song song với cạnh $BC$ và cách nó $1$ khoảng bằng $\sqrt{a}$, và đường thẳng song song với cạnh $AC$ cách nó $1$ khoảng bằng $\sqrt{b}$ cắt nhau tại $M$ (xem Hình 6). Khi đó từ kết quả trên, và từ giả thiết $\sqrt{a} + \sqrt{b} + \sqrt{c} = \dfrac{\sqrt{3}}{2}$, suy ra khoảng cách từ $M$ xuống cạnh $AB$ chính là $\sqrt{c}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/193/figures/fig-14-h6-bai-toan-5.svg' | relative_url }}" alt="Hình 6 — Tam giác đều ABC và điểm M với các khoảng cách căn a, căn b, căn c">
  <figcaption>Hình 6</figcaption>
</figure>

Từ định lí Pitago, dễ thấy $x = MA^2,\; y = MB^2,\; z = MC^2$ chính là một nghiệm của hệ đã cho. Bằng phương pháp phản chứng các bạn có thể chứng minh một cách không lấy gì làm khó khăn, rằng hệ đã cho chỉ có một nghiệm duy nhất trên.

---

## Bài tập tự luyện

Để kết thúc cho bài toán, xin mời các bạn hãy làm quen với phương pháp chúng tôi vừa trình bày ở trên qua một số ví dụ sau đây:

1. Biện luận theo $a$ số nghiệm của hệ:
   $$\begin{cases} |x| + 2|y| = 4 \\ (x - 2a)(y - a) = 0. \end{cases}$$
2. Tìm $m$ để bất phương trình sau có nghiệm:
   $$mx - \sqrt{x - 3} \le m + 1.$$
3. Tìm $a$ để có ít nhất một điểm của đoạn $AC$ có tọa độ là nghiệm của hệ:
   $$\begin{cases} 3x + 2y + 2a \le 0 \\ 6x - 2y + 7a \le 0, \end{cases}$$
   trong đó $A(-2, -3);\; C(6, 1)$.
4. Tìm $m$ để hệ sau có hai nghiệm $(x_1, y_1);\; (x_2, y_2)$ và đại lượng $(x_2 - x_1)^2 + (y_2 - y_1)^2$ đạt giá trị lớn nhất:
   $$\begin{cases} x + my - m = 0 \\ x^2 + y^2 - x^2 = 0. \end{cases}$$
   *(Chú thích biên tập: Bản in gốc in phương trình thứ hai là $x^2 + y^2 - x^2 = 0$; rất có thể là lỗi sắp chữ của phương trình đường tròn, chẳng hạn $x^2 + y^2 - 2x = 0$ hoặc $x^2 + y^2 - x = 0$.)*
