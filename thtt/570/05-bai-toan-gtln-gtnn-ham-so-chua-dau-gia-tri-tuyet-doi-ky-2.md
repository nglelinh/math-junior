---
layout: thtt_article
title: "Bài toán về giá trị lớn nhất, giá trị nhỏ nhất của hàm số chứa dấu giá trị tuyệt đối (Kỳ 2)"
slug: "bai-toan-gtln-gtnn-ham-so-chua-dau-gia-tri-tuyet-doi-ky-2"
section: "Diễn đàn dạy học toán"
author: "Lê Tài Thắng (GV THPT Yên Phong 1, Bắc Ninh)"
issue: 570
month: 12
year: 2024
magazine_pages: "15–19"
pages: "15–19"
lang: vi
permalink: /thtt/570/bai-toan-gtln-gtnn-ham-so-chua-dau-gia-tri-tuyet-doi-ky-2/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

*(Kỳ 2)*

**Câu 5.** *Cho hàm số $f(x) = \lvert x^4 - 4x^3 + 4x^2 + a \rvert$. Gọi $M, m$ lần lượt là giá trị lớn nhất, giá trị nhỏ nhất của hàm số đã cho trên đoạn $[0; 2]$. Có bao nhiêu số nguyên $a$ thuộc đoạn $[-3; 3]$ sao cho $M \le 2m$?*
- A. $3$
- B. $7$
- C. $6$
- D. $5$

**Lời giải.** Xét hàm số $g(x) = x^4 - 4x^3 + 4x^2 + a$ trên đoạn $[0; 2]$. Ta có:
$$g'(x) = 4x^3 - 12x^2 + 8x;\qquad g'(x) = 0 \Leftrightarrow 4x^3 - 12x^2 + 8x = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \\ x = 1 \\ x = 2. \end{array}\right.$$
Suy ra $g(x) \in [a; a + 1]$. Do $M \le 2m$ nên $m > 0$. Suy ra:
$$M = \max\{\lvert a \rvert; \lvert a + 1 \rvert\} = \frac{\lvert 2a + 1 \rvert + 1}{2};\qquad m = \min\{\lvert a \rvert; \lvert a + 1 \rvert\} = \frac{\lvert 2a + 1 \rvert - 1}{2}.$$
Theo giả thiết ta có:
$$M \le 2m \Leftrightarrow \frac{\lvert 2a + 1 \rvert + 1}{2} \le 2 \cdot \frac{\lvert 2a + 1 \rvert - 1}{2} \Leftrightarrow \lvert 2a + 1 \rvert \ge 3 \Leftrightarrow \left[\begin{array}{l} a \ge 1 \\ a \le -2. \end{array}\right.$$
(Chú ý: bất đẳng thức trên bài in có dòng $3\lvert 2a + 1 \rvert^2 - 10\lvert 2a + 1 \rvert + 3 \ge 0 \Leftrightarrow \lvert 2a + 1 \rvert \ge 3$ hoặc $\lvert 2a + 1 \rvert \le \dfrac{1}{3}$, tương ứng $a \ge 1,\ a \le -2,$ hoặc $-\dfrac{2}{3} \le a \le -\dfrac{1}{3}$.) Do $a$ nguyên nên có $5$ giá trị của $a$ thuộc đoạn $[-3; 3]$ ($a \in \{-3; -2; 1; 2; 3\}$). **Chọn D.**

---

**Câu 6.** *Để giá trị lớn nhất của hàm số $y = f(x) = \lvert x^3 - 3x + 2m - 1 \rvert$ trên đoạn $[0; 2]$ là nhỏ nhất thì giá trị của $m$ thuộc:*
- A. $(0; 1)$
- B. $[-1; 0]$
- C. $(1; 2)$
- D. $(-2; -1)$

**Lời giải.** Xét hàm số $y = g(x) = x^3 - 3x + 2m - 1$ trên đoạn $[0; 2]$. Ta có:
$$g'(x) = 3x^2 - 3 = 0 \Leftrightarrow \left[\begin{array}{l} x = -1 \text{ (loại)} \\ x = 1. \end{array}\right.$$
Ta có $g(0) = 2m - 1;\ g(1) = 2m - 3;\ g(2) = 2m + 1$. Suy ra $F = \max_{[0;2]} f(x) = \max\{\lvert 2m - 3 \rvert; \lvert 2m + 1 \rvert\}$.

*Cách 1.* So sánh hai giá trị $\lvert 2m - 3 \rvert$ và $\lvert 2m + 1 \rvert$.
- Nếu $\lvert 2m - 3 \rvert \le \lvert 2m + 1 \rvert \Leftrightarrow (2m - 3)^2 \le (2m + 1)^2 \Leftrightarrow 8 \le 16m \Leftrightarrow m \ge \dfrac{1}{2}$ thì $F = \lvert 2m + 1 \rvert \ge \left\lvert 2 \cdot \dfrac{1}{2} + 1 \right\rvert = 2$. Suy ra $F_{\min} = 2 \Leftrightarrow m = \dfrac{1}{2}$.
- Nếu $\lvert 2m - 3 \rvert > \lvert 2m + 1 \rvert \Leftrightarrow m < \dfrac{1}{2}$ thì $F = \lvert 2m - 3 \rvert = 3 - 2m > 3 - 2 \cdot \dfrac{1}{2} = 2$.

Suy ra $F_{\min} = 2 \Leftrightarrow m = \dfrac{1}{2}$. Vậy $m \in (0; 1)$. **Chọn A.**

*Cách 2.* Áp dụng công thức:
$$F = \max\{\lvert 2m - 3 \rvert; \lvert 2m + 1 \rvert\} = \frac{\lvert 4m - 2 \rvert + 4}{2} \ge 2 \Rightarrow F_{\min} = 2 \Leftrightarrow m = \frac{1}{2}.$$

*Cách 3.* Áp dụng BĐT chứa dấu giá trị tuyệt đối. Ta có:
$$\begin{cases} F \ge \lvert 2m - 3 \rvert \\ F \ge \lvert 2m + 1 \rvert \end{cases} \Rightarrow F \ge \frac{\lvert 2m + 1 \rvert + \lvert 2m - 3 \rvert}{2} = \frac{\lvert 2m + 1 \rvert + \lvert 3 - 2m \rvert}{2} \ge \frac{\lvert 2m + 1 + 3 - 2m \rvert}{2} = 2.$$
Dấu bằng xảy ra khi $\begin{cases} \lvert 2m - 3 \rvert = \lvert 2m + 1 \rvert = 2 \\ (2m + 1)(3 - 2m) \ge 0 \end{cases} \Leftrightarrow m = \dfrac{1}{2}$.

*Cách 4.* Vẽ đồ thị hàm số $y = \max\{\lvert 2m - 3 \rvert; \lvert 2m + 1 \rvert\}$. Trên hình vẽ đồ thị là phần màu hồng. Dễ dàng suy ra $F_{\min} = 2 \Leftrightarrow m = \dfrac{1}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-05-1.svg' | relative_url }}" alt="Đồ thị hàm số y = max(|2m - 3|, |2m + 1|)">
</figure>

---

**Câu 7.** *Cho hàm số $f(x) = \dfrac{x - m^2 + m}{x + 1}$ với $m$ là tham số thực. Biết rằng có hai giá trị khác nhau của $m$ là $m_1$ và $m_2$ để giá trị lớn nhất của hàm số $g(x) = \lvert f(x) \rvert$ với $x \in [1; 2]$ đạt giá trị nhỏ nhất. Tích $T = m_1 m_2$ là:*
- A. $1$
- B. $-\dfrac{6}{5}$
- C. $-\dfrac{8}{5}$
- D. $-\dfrac{7}{5}$

**Lời giải.** Ta có $f'(x) = \dfrac{m^2 - m + 1}{(x + 1)^2} > 0,\ \forall x \in [1; 2]$, suy ra:
$$\max_{x \in [1; 2]} g(x) = \max\{\lvert f(1) \rvert; \lvert f(2) \rvert\} = \max\left\{\frac{\lvert 1 - m^2 + m \rvert}{2};\ \frac{\lvert 2 - m^2 + m \rvert}{3}\right\}$$
$$\ge \frac{\lvert 1 - m^2 + m \rvert + \lvert 2 - m^2 + m \rvert}{5} \ge \frac{\lvert 2 - m^2 + m - 1 + m^2 - m \rvert}{5} = \frac{1}{5}.$$
Suy ra $\max_{x \in [1; 2]} g(x) = \dfrac{1}{5} \Leftrightarrow \begin{cases} \lvert f(1) \rvert = \lvert f(2) \rvert = \dfrac{1}{5} \\ (2 - m^2 + m)(m^2 - m - 1) \ge 0 \end{cases} \Leftrightarrow \dfrac{m^2 - m - 1}{2} = \dfrac{2 - m^2 + m}{3} \Leftrightarrow 5m^2 - 5m - 7 = 0 \Rightarrow T = m_1 m_2 = -\dfrac{7}{5}$. **Chọn D.**

*Nhận xét.* Ta có $\lvert f(1) \rvert = \dfrac{\lvert 1 - m^2 + m \rvert}{2};\ \lvert f(2) \rvert = \dfrac{\lvert 2 - m^2 + m \rvert}{3}$. Ở đây ta đã khéo sử dụng $\max_{x \in [1; 2]} g(x) = \max\{\lvert f(1) \rvert; \lvert f(2) \rvert\} \ge \dfrac{2\lvert f(1) \rvert + 3\lvert f(2) \rvert}{5}$ để làm mất mẫu số của các phân số $\lvert f(1) \rvert,\ \lvert f(2) \rvert$ và sử dụng bất đẳng thức về trị tuyệt đối để tìm giá trị nhỏ nhất. Còn nếu sử dụng tính chất $\max\{\lvert f(1) \rvert; \lvert f(2) \rvert\} = \dfrac{\lvert f(1) + f(2) \rvert + \lvert f(1) - f(2) \rvert}{2}$ thì bài toán sẽ phức tạp hơn rất nhiều.

---

### Dạng 2: Bài toán liên quan GTLN–GTNN của hàm số $y = \lvert f(x) \rvert + mx$

**Câu 8.** *Biết giá trị lớn nhất của hàm số $y = f(x) = \lvert 2x^3 - 15x + m - 5 \rvert + 9x$ trên $[0; 3]$ bằng $60$. Tính tổng tất cả các giá trị của tham số thực $m$.*
- A. $48$
- B. $5$
- C. $6$
- D. $62$

**Lời giải.** Ta có $\max_{[0; 3]} f(x) = 60 \Leftrightarrow f(x) \le 60,\ \forall x \in [0; 3]$ và $\exists x_0 \in [0; 3]$ sao cho $f(x_0) = 60$.

Ta có:
$$f(x) \le 60 \Leftrightarrow \lvert 2x^3 - 15x + m - 5 \rvert + 9x \le 60 \Leftrightarrow \lvert 2x^3 - 15x + m - 5 \rvert \le 60 - 9x$$
$$\Leftrightarrow 9x - 60 \le 2x^3 - 15x + m - 5 \le 60 - 9x \Leftrightarrow -2x^3 + 24x - 55 \le m \le -2x^3 + 6x + 65,\ \forall x \in [0; 3].$$
Vì $-2x^3 + 6x + 65 \ge 29,\ \forall x \in [0; 3]$ nên $m \le -2x^3 + 6x + 65,\ \forall x \in [0; 3] \Leftrightarrow m \le 29$.
Tương tự, $-2x^3 + 24x - 55 \le -23,\ \forall x \in [0; 3]$ nên $-2x^3 + 24x - 55 \le m,\ \forall x \in [0; 3] \Leftrightarrow m \ge -23$.
Vậy $-23 \le m \le 29$ thì $f(x) \le 60,\ \forall x \in [0; 3]$.

Để $\exists x_0 \in [0; 3]$ sao cho $f(x_0) = 60$ thì $\left[\begin{array}{l} -2x^3 + 24x - 55 = m \\ -2x^3 + 6x + 65 = m \end{array}\right.$ có nghiệm trên $[0; 3]$, hay $\left[\begin{array}{l} m \ge 29 \\ m \le -23. \end{array}\right.$ Kết hợp với $-23 \le m \le 29$ ta có $\left[\begin{array}{l} m = 29 \\ m = -23 \end{array}\right.$ thì $\max_{[0; 3]} f(x) = 60$. Khi đó tổng các giá trị của $m$ là $29 - 23 = 6$. **Chọn C.**

---

**Câu 9.** *Biết tập hợp $S$ chứa tất cả các giá trị của tham số $m$ thỏa mãn giá trị nhỏ nhất của hàm số $y = \lvert x^2 - 4 \rvert - mx$ bằng $-1$. Tổng bình phương các phần tử thuộc tập $S$ bằng:*
- A. $\dfrac{1}{8}$
- B. $\dfrac{1}{2}$
- C. $\dfrac{1}{16}$
- D. $\dfrac{1}{4}$

**Lời giải.** Từ giả thiết ta có được $\lvert x^2 - 4 \rvert - mx \ge -1,\ \forall x \in \mathbb{R} \Leftrightarrow \lvert x^2 - 4 \rvert \ge mx - 1,\ \forall x \in \mathbb{R}$.

Nhận thấy đường thẳng $d: y = mx - 1$ luôn đi qua điểm $A(0; -1)$ khi $m$ thay đổi. Yêu cầu của bài toán tương đương với việc tìm $m$ để đường thẳng $d: y = mx - 1$ luôn nằm phía dưới đồ thị của hàm số $y = \lvert x^2 - 4 \rvert$ và chúng phải có điểm chung.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-05-2.svg' | relative_url }}" alt="Đồ thị hàm số y = |x^2 - 4| và đường thẳng d: y = mx - 1">
</figure>

Từ đồ thị của hàm số $y = \lvert x^2 - 4 \rvert$ chúng ta có thể thấy rằng yêu cầu bài toán được thực hiện bởi các trường hợp sau:
- **TH1:** $d: y = mx - 1$ đi qua $B(-2; 0) \Rightarrow m = -\dfrac{1}{2}$.
- **TH2:** $d: y = mx - 1$ đi qua $C(2; 0) \Rightarrow m = \dfrac{1}{2}$.

Vậy $S = \left\{-\dfrac{1}{2};\ \dfrac{1}{2}\right\}$, tổng bình phương các phần tử của $S$ bằng $\dfrac{1}{2}$. **Chọn B.**

---

**Câu 10.** *Có tất cả bao nhiêu giá trị nguyên của $m$ để hàm số $y = \lvert x^2 - 5x + 4 \rvert + mx$ có giá trị nhỏ nhất lớn hơn $1$?*
- A. $2$
- B. $7$
- C. $8$
- D. Vô số

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-05-3.svg' | relative_url }}" alt="Đồ thị hàm số y = |x^2 - 5x + 4| và đường thẳng Delta_m">
</figure>

Ta có $\min y > 1 \Leftrightarrow y = \lvert x^2 - 5x + 4 \rvert + mx > 1,\ \forall x \in \mathbb{R} \Leftrightarrow \lvert x^2 - 5x + 4 \rvert > -mx + 1,\ \forall x \in \mathbb{R}$. Điều kiện trên xảy ra khi và chỉ khi đồ thị $(C): y = \lvert x^2 - 5x + 4 \rvert$ nằm hoàn toàn phía trên đường thẳng $(\Delta_m): y = -mx + 1$.

Đồ thị $(C)$ như hình vẽ, khi $m$ thay đổi thì đường thẳng $(\Delta_m)$ quay quanh điểm $A(0; 1)$.
- Đường thẳng $(\Delta_m)$ đi qua điểm $B(1; 0) \Rightarrow 0 = -m \cdot 1 + 1 \Leftrightarrow m = 1$.
- Đường thẳng $(\Delta_m)$ tiếp xúc đồ thị $(C)$ tại điểm có hoành độ âm $\Leftrightarrow x^2 - 5x + 4 = -mx + 1$ hay $x^2 - (5 - m)x + 3 = 0$ có nghiệm kép âm:
  $$\begin{cases} \Delta = (5 - m)^2 - 12 = 0 \\ x = -\dfrac{b}{2a} = \dfrac{5 - m}{2} < 0 \end{cases} \Leftrightarrow \begin{cases} m = 5 \pm 2\sqrt{3} \\ m > 5 \end{cases} \Leftrightarrow m = 5 + 2\sqrt{3}.$$

Từ hình vẽ ta thấy đồ thị $(C)$ nằm hoàn toàn phía trên đường thẳng $(\Delta_m) \Leftrightarrow 1 < m < 5 + 2\sqrt{3}$. Vậy các giá trị nguyên của $m$ là $m \in \{2; 3; \ldots; 8\}$ (7 giá trị) thỏa yêu cầu bài toán. **Chọn B.**

---

### III. Bài tập áp dụng

**Câu 1.** Gọi $S$ là tập hợp tất cả các giá trị thực của tham số $m$ sao cho giá trị lớn nhất của hàm số $y = \left\lvert \dfrac{x^2 + mx + m}{x + 1} \right\rvert$ trên $[1; 2]$ bằng $2$. Số phần tử của $S$ là:
A. $3$ · B. $1$ · C. $4$ · D. $2$.

**Câu 2.** Cho hàm số $y = f(x) = \lvert x^4 - 2x^2 + a \rvert$ ($a$ là tham số thực). Gọi $M, m$ lần lượt là giá trị lớn nhất và giá trị nhỏ nhất của hàm số trên đoạn $[-2; 1]$. Tổng các giá trị của tham số thực $a$ để $2M + 3m = 23$ là:
A. $-\dfrac{7}{2}$ · B. $-7$ · C. $-14$ · D. $-\dfrac{35}{2}$.

**Câu 3.** Cho hàm số $y = \lvert x^4 - 2x^3 + x^2 + a \rvert$. Có bao nhiêu số nguyên $a$ sao cho $\max_{[-1; 2]} y \le 2020$?
A. $4037$ · B. $4036$ · C. $4038$ · D. $2021$.

**Câu 4.** Cho hàm số $f(x) = \dfrac{x - m^2 + m}{x + 1}$ ($m$ là tham số thực). Gọi $S$ là tập các giá trị của $m$ sao cho $\max_{[1; 2]} \lvert f(x) \rvert = 2\min_{[1; 2]} \lvert f(x) \rvert$. Tích tất cả các phần tử của $S$ là:
A. $-5$ · B. $\dfrac{5}{2}$ · C. $1$ · D. $2$.

**Câu 5.** Cho hàm số $f(x) = x^3 - 3x^2 + 1$. Có tất cả bao nhiêu giá trị nguyên của tham số $m$ để hàm số $y = \lvert f(\sin x + \sqrt{3}\cos x) + m \rvert$ có giá trị nhỏ nhất không vượt quá $5$?
A. $30$ · B. $32$ · C. $31$ · D. $29$.

**Câu 6.** Cho hàm số $f(x) = \left\lvert 4x - x^2 - 2\sqrt{(x + 1)(5 - x)} + m \right\rvert$ với $m$ là tham số. Có bao nhiêu giá trị của tham số $m$ để giá trị lớn nhất của hàm số trên đạt giá trị nhỏ nhất?
A. $1$ · B. $2$ · C. $3$ · D. $4$.

**Câu 7.** Cho $x, y$ là các số thực thỏa mãn $x\sqrt{1 - y^2} + y\sqrt{1 - x^2} = 1$. Gọi $S$ là tập hợp tất cả các giá trị tham số thực $m$ để giá trị nhỏ nhất của $P = \lvert (x + y)(2xy - 2) + m \rvert$ bằng $\dfrac{1}{2}$. Số phần tử của $S$ là:
A. $1$ · B. $2$ · C. $0$ · D. $4$.

**Câu 8.** Cho hàm số $y = \left\lvert 2x - x^2 - \sqrt{(x + 1)(3 - x)} + m \right\rvert$ với $m$ là tham số thực. Khi giá trị lớn nhất của hàm số đạt giá trị nhỏ nhất thì khẳng định nào sau đây đúng?
A. $m \in (0; 1)$ · B. $m \in (1; 2)$ · C. $m \in (2; 3)$ · D. $m \in (3; 4)$.

**Câu 9.** Có bao nhiêu giá trị của tham số thực $m$ để GTNN của hàm số $y = \lvert x^2 - 2x + m \rvert + 4x$ bằng $-1$?
A. $0$ · B. $1$ · C. $2$ · D. $3$.

**Câu 10.** Xét hàm số $f(x) = \left\lvert \dfrac{mx - 2\sqrt{x + 4} }{2x + 4} \right\rvert$, với $m$ là tham số thực. Có bao nhiêu số nguyên $m$ thỏa mãn điều kiện $0 < \min_{[-1; 1]} f(x) < 1$?
A. $4$ · B. $8$ · C. $2$ · D. $1$.

**Câu 11.** Cho hàm số $f(x) = \lvert x^2 + ax + b \rvert$. Gọi $M$ là giá trị lớn nhất của hàm số trên đoạn $[-1; 3]$. Khi $M$ đạt giá trị nhỏ nhất, giá trị của biểu thức $a + 2b$ bằng:
A. $3$ · B. $4$ · C. $-4$ · D. $2$.

**Câu 12.** Cho $f(x) = ax^2 + bx + c$ thỏa mãn $\lvert f(x) \rvert \le 1$ khi $\lvert x \rvert \le 1$. Giá trị lớn nhất của hàm số $y = \lvert f(x) \rvert$ khi $\lvert x \rvert \le 4$ là:
A. $16$ · B. $31$ · C. $32$ · D. $24$.

**Kết luận.** Trong khuôn khổ bài viết, tác giả muốn hướng dẫn cho các em học sinh một số kiến thức cần thiết nhất để các em có cách nhìn cơ bản nhưng khái quát về dạng toán này. Bài viết dựa trên kinh nghiệm của bản thân tác giả khi dạy ôn luyện cho học sinh chuyên đề này. Mục đích bài viết là đưa ra một hệ thống những bài tập giúp học sinh hiểu rõ bản chất của phương pháp giải một số bài toán GTLN, GTNN của hàm số chứa dấu giá trị tuyệt đối có tham số. Từ đó, học sinh có thể giải các bài toán tương tự, hoặc tìm ra cách giải cho các bài toán mới. Điều này sẽ kích thích sự say mê, tìm tòi khám phá, nâng cao năng lực tự học ở mỗi học sinh. Bài viết có lẽ còn những thiếu sót, rất mong được quý thầy cô và bạn đọc đóng góp ý kiến để những bài viết sau được tốt hơn.
