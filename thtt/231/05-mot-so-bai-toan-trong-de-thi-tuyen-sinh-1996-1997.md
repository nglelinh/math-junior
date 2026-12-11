---
layout: thtt_article
title: "Một số bài toán trong đề thi tuyển sinh đợt I và II năm học 1996 – 1997"
slug: "05-mot-so-bai-toan-trong-de-thi-tuyen-sinh-1996-1997"
section: "Dành cho các bạn chuẩn bị thi vào Đại học"
author: "Tạ Ngọc Trí"
issue: 231
month: "09"
year: 1996
magazine_pages: "10–11, 13"
pages: "10–11, 13"
lang: vi
permalink: /thtt/231/05-mot-so-bai-toan-trong-de-thi-tuyen-sinh-1996-1997/
---

Trong hai đợt thi vào đại học đầu tiên vừa qua, nhiều học sinh đã rất lúng túng khi gặp phải các bài toán trong các đề thi. Thực chất các bài toán đó đòi hỏi các bạn phải khéo léo vận dụng kiến thức đã học và là kết quả của các bài toán quen thuộc khác. Tôi xin dẫn chứng ra đây một số bài toán kiểu đó, mong rằng qua đây giúp các bạn tự tin hơn khi làm các bài thi trong mùa thi năm sau.

---

### Bài toán 1 *(Câu I – Đề thi tuyển sinh ĐHQG Hà Nội)*

1) Khảo sát sự biến thiên và vẽ đồ thị hàm số:
$$y = \frac{(x + 1)^3}{(x - 1)^2}.$$
2) Biện luận theo $k$ số nghiệm của phương trình:
$$(x + 1)^3 - k(x - 1)^2 = 0.$$

**Tóm tắt lời giải.**

1) Tập xác định: $D_y = \mathbb{R} \setminus \{1\}$.

- $\forall x \in D_y$ có:
$$y' = \frac{(x + 1)^2(x - 5)}{(x - 1)^3} = 0 \iff x = -1 \quad \text{hoặc} \quad x = 5.$$
- Tiệm cận:
  - Tiệm cận đứng: $x = 1$ vì $\lim\limits_{x \to 1} \dfrac{(x + 1)^3}{(x - 1)^2} = +\infty$.
  - Tiệm cận xiên: có $y = \dfrac{(x + 1)^3}{(x - 1)^2} = x + 5 + \dfrac{12x - 4}{(x - 1)^2}$. Đường thẳng $y = x + 5$ là tiệm cận xiên vì:
  $$\lim_{x \to \infty}\left[\frac{(x + 1)^3}{(x - 1)^2} - (x + 5)\right] = 0.$$
- Bảng biến thiên:

| $x$ | $-\infty$ | | $-1$ | | $1$ | | $5$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y'$ | | $+$ | $0$ | $+$ | $\Vert$ | $-$ | $0$ | $+$ | |
| $y$ | $-\infty$ | $\nearrow$ | $0$ | $\nearrow$ | $+\infty \;\Vert\; +\infty$ | $\searrow$ | $\dfrac{27}{2}$ | $\nearrow$ | $+\infty$ |

- Đồ thị:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/231/figures/fig-07-ts-1996-b1-dothi.svg' | relative_url }}" alt="Đồ thị hàm số y = (x+1)^3 / (x-1)^2 cùng tiệm cận đứng x = 1 và tiệm cận xiên y = x + 5">
  <figcaption>Đồ thị hàm số $y = \dfrac{(x + 1)^3}{(x - 1)^2}$</figcaption>
</figure>

2) Đưa phương trình đã cho về phương trình tương đương:
$$\frac{(x + 1)^3}{(x - 1)^2} = k.$$
Từ đồ thị của hàm số của câu 1) kết luận dễ dàng:
- $k > \dfrac{27}{2}$: phương trình có $3$ nghiệm.
- $k = \dfrac{27}{2}$: phương trình có $2$ nghiệm.
- $k < \dfrac{27}{2}$: phương trình có $1$ nghiệm.

**Nhận xét.** Nhiều học sinh nói rằng đây là bài toán "lạ" vì chưa học loại hàm số này. Một số khác không vẽ được đồ thị vì thấy đường cong cắt tiệm cận xiên. Các bạn luôn nhớ bài toán khảo sát luôn luôn được giải quyết theo từng bước trong sách đã nêu. Ngoài ra tiệm cận xiên với đồ thị hàm số đó là tiệm cận tại vô tận.

---

### Bài toán 2 *(Câu III (2) – Đề thi tuyển sinh Đại học Ngoại thương)*

Chứng minh rằng:
$$m_a \cdot m_b \cdot m_c \le \frac{27}{8}R^3 \tag{1}$$
với $m_a, m_b, m_c$ là các trung tuyến ứng với các cạnh $a, b, c$; $R$ là bán kính vòng tròn ngoại tiếp tam giác.

**Tóm tắt lời giải.**
$$(1) \iff m_a^2 \cdot m_b^2 \cdot m_c^2 \le \left(\frac{27}{8}R^3\right)^2. \tag{2}$$
Ta đi chứng minh $(2)$. Áp dụng bất đẳng thức Côsi cho ba số $m_a^2,\; m_b^2,\; m_c^2$ có:
$$m_a^2 \cdot m_b^2 \cdot m_c^2 \le \left(\frac{m_a^2 + m_b^2 + m_c^2}{3}\right)^3 = \left(\frac{a^2 + b^2 + c^2}{4}\right)^3 = R^6(\sin^2 A + \sin^2 B + \sin^2 C)^3$$
(vì $m_a^2 = \dfrac{2b^2 + 2c^2 - a^2}{4}$, $m_b^2 = \dfrac{2a^2 + 2c^2 - b^2}{4}$, $m_c^2 = \dfrac{2a^2 + 2b^2 - c^2}{4}$).

Áp dụng kết quả quen thuộc $\sin^2 A + \sin^2 B + \sin^2 C \le \dfrac{9}{4}$ có:
$$m_a^2 \cdot m_b^2 \cdot m_c^2 \le R^6\left(\frac{9}{4}\right)^3 = \left(\frac{27}{8}R^3\right)^2.$$
Tức là $(2)$ được chứng minh, do đó $(1)$ được chứng minh.

**Nhận xét.** Mấu chốt của lời giải trên là đưa về $(2)$ để sử dụng các công thức quen thuộc đã biết.

---

### Bài toán 3 *(Câu V – Đề thi tuyển sinh Đại học Bách khoa)*

Tìm giá trị lớn nhất của hàm số
$$y = \cos^p x \sin^q x \qquad \left(0 \le x \le \frac{\pi}{2}\right),$$
với $p, q$ là các số tự nhiên lớn hơn $1$.

**Tóm tắt lời giải.** Ta đi tìm giá trị lớn nhất của hàm số $y^2 = \cos^{2p} x \sin^{2q} x$.

Đặt $t = \cos^2 x$, ta đi khảo sát hàm số $g(t) = t^p(1 - t)^q$ với $t \in [0, 1]$. Dễ dàng tìm được:
$$g'(t) = p \cdot t^{p-1}(1 - t)^q - q \cdot t^p(1 - t)^{q-1} = t^{p-1}(1 - t)^{q-1}\left[p - (p + q)t\right]$$
và lập bảng biến thiên của $g(t)$ như sau:

| $t$ | $0$ | | $\dfrac{p}{p + q}$ | | $1$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $g'(t)$ | $0$ | $+$ | $0$ | $-$ | $0$ |
| $g(t)$ | $0$ | $\nearrow$ | $\left(\dfrac{p}{p + q}\right)^p\left(\dfrac{q}{p + q}\right)^q$ | $\searrow$ | $0$ |

Từ đó $g(t)$ đạt giá trị lớn nhất là $\left(\dfrac{p}{p + q}\right)^p\left(\dfrac{q}{p + q}\right)^q$ khi $t = \dfrac{p}{p + q}$, tức là hàm số $y$ đạt giá trị lớn nhất
$$\left(\frac{p}{p + q}\right)^{p/2}\left(\frac{q}{p + q}\right)^{q/2} \quad \text{khi } x = \arccos\sqrt{\frac{p}{p + q}}.$$

**Nhận xét.** Mấu chốt của lời giải là đi xét hàm $y^2$.

---

### Bài toán 4 *(Câu III.2 – Đề thi tuyển sinh Học viện Quan hệ Quốc tế)*

Giải phương trình:
$$\sin\frac{5x}{2} = 5\cos^3 x \sin\frac{x}{2}. \tag{3}$$

**Giải.**
$$\begin{aligned}
(3) &\iff \sin\frac{5x}{2} - \sin\frac{x}{2} = \sin\frac{x}{2}(5\cos^3 x - 1) \tag{4} \\
&\iff 2\cos\frac{3x}{2}\sin x - \sin\frac{x}{2}(5\cos^3 x - 1) = 0 \\
&\iff \sin\frac{x}{2}\left(4\cos\frac{3x}{2}\cos\frac{x}{2} - 5\cos^3 x + 1\right) = 0.
\end{aligned}$$

a) $\sin\dfrac{x}{2} = 0 \iff \dfrac{x}{2} = k\pi \iff x = 2k\pi\; (k \in \mathbb{Z})$.

b) $4\cos\dfrac{3x}{2}\cos\dfrac{x}{2} - 5\cos^3 x + 1 = 0$
$$\iff 5\cos^3 x - 2(\cos 2x + \cos x) - 1 = 0 \iff 5\cos^3 x - 4\cos^2 x - 2\cos x + 1 = 0$$
$$\iff \cos x = 1 \quad \text{hoặc} \quad \cos x = \frac{-1 \pm \sqrt{21}}{10}$$
$$\iff x = 2k\pi \quad \text{hoặc} \quad x = \pm\arccos\frac{-1 \pm \sqrt{21}}{10} + 2k\pi.$$

**Kết luận.** Nghiệm của phương trình đã cho là $x = 2k\pi$ hoặc $x = \pm\arccos\dfrac{-1 \pm \sqrt{21}}{10} + 2k\pi$ ($k \in \mathbb{Z}$).

**Nhận xét.** Mấu chốt của lời giải là chuyển $(3)$ thành $(4)$. Các bạn hãy suy nghĩ xem tại sao như thế.

---

### Bài toán 5 *(Câu IV–II – Đề thi tuyển sinh Đại học Tài chính Kế toán)*

Tính:
$$I = \int \frac{dx}{\sqrt[4]{\sin^3 x \cos^5 x}}.$$

**Giải.** Nhận xét:
$$\frac{1}{\sqrt[4]{\sin^3 x \cos^5 x}} = \frac{1}{\sqrt[4]{\sin^3 x \cdot \dfrac{\cos^8 x}{\cos^3 x}}} = \frac{1}{\cos^2 x \sqrt[4]{\operatorname{tg}^3 x}} = \frac{(\operatorname{tg} x)^{-3/4}}{\cos^2 x}.$$
Vậy:
$$I = \int \frac{(\operatorname{tg} x)^{-3/4}\,dx}{\cos^2 x} = \int (\operatorname{tg} x)^{-3/4}\,d(\operatorname{tg} x) = 4\sqrt[4]{\operatorname{tg} x} + C.$$

---

### Bài toán 6 *(Câu III.1 – Đề thi tuyển sinh ĐHSP Hà Nội II)*

Tìm GTLN và GTNN của hàm số:
$$y = \frac{1}{\sqrt{\cos x} + \sqrt{\sin x}}.$$

**Tóm tắt lời giải.** Ta tránh "bẫy" ở đây bằng cách đi tìm GTLN và GTNN của hàm số $g(x) = \sqrt{\cos x} + \sqrt{\sin x}$. Khảo sát hàm $g(x)$ ta dễ dàng tìm được GTLN của $g(x)$ là $\dfrac{2}{\sqrt[4]{2}}$ và GTNN của $g(x)$ là $1$. Từ đó GTLN của hàm số $y$ là $1$ và GTNN của hàm số $y$ là $\dfrac{\sqrt[4]{2}}{2}$.

---

Qua 6 bài toán trên đây, tôi muốn rằng khi làm bài thi môn toán, các bạn hãy bình tĩnh, sáng tạo, luôn luôn tự tin vào bản thân để vận dụng sáng tạo các kiến thức đưa bài toán mới về các bài toán mà các bạn đã biết. Tôi nghĩ rằng bằng cách như vậy chắc chắn các bạn sẽ có một kết quả tốt đẹp.
