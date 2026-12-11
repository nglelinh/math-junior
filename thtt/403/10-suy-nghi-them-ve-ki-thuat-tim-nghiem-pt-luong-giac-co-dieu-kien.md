---
layout: thtt_article
title: "Suy nghĩ thêm về kĩ thuật tìm nghiệm của phương trình lượng giác có điều kiện"
slug: "10-suy-nghi-them-ve-ki-thuat-tim-nghiem-pt-luong-giac-co-dieu-kien"
section: "Diễn đàn dạy học toán"
author: "Lê Xuân Khang (GV THPT An Nhơn 1, Bình Định)"
issue: 403
month: "01"
year: 2011
magazine_pages: "14–15, 27"
pages: "14–15, 27"
lang: vi
permalink: /thtt/403/10-suy-nghi-them-ve-ki-thuat-tim-nghiem-pt-luong-giac-co-dieu-kien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/403/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

*Về bài toán giải phương trình (PT) lượng giác có điều kiện, trong Tạp chí Toán học và Tuổi trẻ số 389 đã đưa ra 5 phương pháp cơ bản để đối chiếu điều kiện. Với một cách nhìn khác, trong bài viết này tôi xin giới thiệu thêm đến bạn đọc hai phương pháp đối chiếu điều kiện, có sự hỗ trợ của máy tính cầm tay, để kết luận nghiệm của PT lượng giác có điều kiện.*

### I. PHƯƠNG PHÁP THỬ TRỰC TIẾP

**Cơ sở của phương pháp.** Giả sử rằng:
- Điều kiện (ĐK) xác định là $f(x) \ne 0$ (hoặc $f(x) \ge 0$, hoặc $f(x) \le 0$) trong đó $f(x)$ là hàm số lượng giác có chu kì $T$.
- PT hệ quả có nghiệm là $x = \alpha + k \cdot \dfrac{2\pi}{n}$, trong đó $k \in \mathbb{Z}$ và $n$ là một số nguyên dương xác định.

Khi đó cách đối chiếu điều kiện như sau:

Nếu $T \le 2\pi$ thì ta chỉ cần thử trực tiếp cung $x$ ứng với $n$ giá trị tự nhiên đầu tiên của $k$ là $0, 1, 2, 3, \ldots, n - 1$. Nếu $(l - 1) \cdot 2\pi < T \le l \cdot 2\pi$ ($l \in \mathbb{N}, l \ge 2$) thì ta cần thử trực tiếp cung $x$ ứng với $ln$ giá trị tự nhiên đầu tiên của $k$ là $0, 1, 2, 3, \ldots, ln - 1$.

**Thí dụ 1.** *Giải phương trình*

$$\tan 2x \tan 3x \tan 5x = \tan 2x - \tan 3x - \tan 5x. \qquad (1)$$

**Lời giải.** ĐK $\cos 2x \ne 0$, $\cos 3x \ne 0$, $\cos 5x \ne 0$.

$$(1) \Leftrightarrow \tan 5x(1 + \tan 2x \tan 3x) = \tan 2x - \tan 3x.$$

Nếu $1 + \tan 2x \tan 3x = 0$ thì $(1) \Leftrightarrow \tan 2x = \tan 3x$. Khi đó $1 + \tan^2 2x = 0$ (vô lí). Do đó $1 + \tan 2x \tan 3x \ne 0$.

Khi đó $(1) \Leftrightarrow \tan 5x = \dfrac{\tan 2x - \tan 3x}{1 + \tan 2x \tan 3x} \Leftrightarrow \tan 5x = \tan(-x) \Leftrightarrow x = \dfrac{k\pi}{6}$ ($k \in \mathbb{Z}$).

*Đối chiếu ĐK:* Vì các hàm $y = \cos 2x$, $y = \cos 3x$ và $y = \cos 5x$ đều có chu kì $T \le 2\pi$ nên ta chỉ cần thử trực tiếp với $k$ là $0, 1, 2, 3, 4, 5$ và thấy $k = 0, 2, 4$ thỏa mãn.

Vậy nghiệm của PT (1) là $x = k2\pi$; $x = \dfrac{\pi}{3} + k2\pi$; $x = \dfrac{2\pi}{3} + k2\pi$ ($k \in \mathbb{Z}$). $\blacksquare$

**Thí dụ 2.** *Giải phương trình*

$$2\sin\left(3x + \frac{\pi}{4}\right) = \sqrt{1 + 8\sin 2x \cos^2 2x}. \qquad (2)$$

**Lời giải.** ĐK $\sin\left(3x + \dfrac{\pi}{4}\right) \ge 0$.

$$\text{PT (2)} \Leftrightarrow 4\sin^2\left(3x + \frac{\pi}{4}\right) = 1 + 8\sin 2x \cos^2 2x$$

$$\Leftrightarrow 2\left(1 - \cos\left(6x + \frac{\pi}{2}\right)\right) = 1 + 4\sin 4x \cos 2x$$

$$\Leftrightarrow 2 + 2\sin 6x = 1 + 2(\sin 6x + \sin 2x)$$

$$\Leftrightarrow \sin 2x = \frac{1}{2} \Leftrightarrow \left[\begin{array}{l} x = \dfrac{\pi}{12} + k\pi \quad (a) \\ x = \dfrac{5\pi}{12} + k\pi \quad (b) \end{array}\right. \quad (k \in \mathbb{Z}).$$

*Đối chiếu ĐK:* Vì hàm $y = \sin\left(3x + \dfrac{\pi}{4}\right)$ có chu kì $T \le 2\pi$ nên cần thử trực tiếp với $k = 0; 1$ và thấy $k = 0$ thì $(a)$ thỏa mãn; $k = 1$ thì $(b)$ thỏa mãn.

Vậy nghiệm của PT (2) là $x = \dfrac{\pi}{12} + k2\pi$; $x = \dfrac{17\pi}{12} + k2\pi$ ($k \in \mathbb{Z}$). $\blacksquare$

*Nhận xét.* Ưu điểm của phương pháp thử trực tiếp là đơn giản, dễ hiểu, rất phù hợp với việc dạy đại trà, nhất là với đối tượng học sinh có lực học trung bình hoặc yếu. Tuy nhiên với $n$ càng lớn thì việc đối chiếu sẽ mất không ít thời gian.

---

### II. PHƯƠNG PHÁP ĐẠI SỐ

**Cơ sở của phương pháp.**

1. Giả sử rằng:
   - ĐK là $x \ne x_0 + m \cdot \dfrac{2\pi}{p}$, trong đó $m \in \mathbb{Z}$ và $p$ là một số nguyên dương đã biết.
   - PT hệ quả có nghiệm là $x = \alpha + k \cdot \dfrac{2\pi}{n}$, trong đó $k \in \mathbb{Z}$ và $n$ là một số nguyên dương xác định. Đặt $x_k = \alpha + k \cdot \dfrac{2\pi}{n}$.

   Từ đó, ta đối chiếu điều kiện như sau:
   - a) Nghiệm $x_k$ bị loại khi và chỉ khi có $m \in \mathbb{Z}$ sao cho $\alpha + k \cdot \dfrac{2\pi}{n} = x_0 + m \cdot \dfrac{2\pi}{p}$.
   - b) Nghiệm $x_k$ nhận được khi và chỉ khi $\forall m \in \mathbb{Z}$, đều có $\alpha + k \cdot \dfrac{2\pi}{n} \ne x_0 + m \cdot \dfrac{2\pi}{p}$.

2. Để việc đối chiếu điều kiện trên được thực hiện dễ dàng, ta cần lưu ý đến hai định lí sau:

   Cho phương trình $ax + by = c$ ($a, b, c \in \mathbb{Z}$). $(*)$

   - *Định lí 1.* Phương trình $(*)$ có nghiệm nguyên nếu và chỉ nếu $D = (a, b)$ là ước của $c$.
   - *Định lí 2.* Nếu phương trình $(*)$ có một nghiệm nguyên $(x_0; y_0)$ thì $(*)$ có vô số nghiệm nguyên. Họ tất cả các nghiệm nguyên của phương trình $(*)$ là
     $$(x_t; y_t) = \left(x_0 + \frac{b}{D}t;\; y_0 - \frac{a}{D}t\right) \quad \text{với } t \in \mathbb{Z}.$$

**Thí dụ 3.** *Giải phương trình*

$$\frac{\sin x \cot 5x}{\cos 9x} = 1. \qquad (3)$$

**Lời giải.** ĐK $\sin 5x \ne 0$, $\cos 9x \ne 0$, tức là $x \ne \dfrac{m\pi}{5}$ và $x \ne \dfrac{(2m + 1)\pi}{18}$ ($m \in \mathbb{Z}$).

$$\text{PT (3)} \Leftrightarrow \sin x \cos 5x = \sin 5x \cos 9x \Leftrightarrow \sin 6x - \sin 4x = \sin 14x - \sin 4x \Leftrightarrow \sin 14x = \sin 6x$$

$$\Leftrightarrow \left[\begin{array}{l} x = \dfrac{k\pi}{4} \quad (a) \\ x = \dfrac{\pi}{20} + \dfrac{k\pi}{10} \quad (b) \end{array}\right. \quad (k \in \mathbb{Z}).$$

*Đối chiếu ĐK:*
- Nghiệm $(a)$ bị loại khi và chỉ khi $k, m \in \mathbb{Z}$ sao cho
  $$\left[\begin{array}{l} \dfrac{k\pi}{4} = \dfrac{m\pi}{5} \\ \dfrac{k\pi}{4} = \dfrac{(2m + 1)\pi}{18} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} 5k - 4m = 0 \quad (a') \\ 9k - 4m = 2 \quad (b') \end{array}\right. \Rightarrow \left[\begin{array}{l} k = 4t \\ k = 2 - 4t \end{array}\right. \quad (t \in \mathbb{Z}).$$
  Vậy với $k$ lẻ, tức là $x = \dfrac{\pi}{4} + \dfrac{t\pi}{2}$ ($t \in \mathbb{Z}$) là nghiệm của PT (3).

- Nghiệm $(b)$ bị loại khi và chỉ khi $k, m \in \mathbb{Z}$ sao cho
  $$\left[\begin{array}{l} \dfrac{\pi}{20} + \dfrac{k\pi}{10} = \dfrac{m\pi}{5} \\ \dfrac{\pi}{20} + \dfrac{k\pi}{10} = \dfrac{(2m + 1)\pi}{18} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} 2k - 4m = -1 \\ 18k - 20m = 1 \end{array}\right.$$
  cả hai PT này đều không có nghiệm nguyên. Suy ra, nghiệm $(b)$ thỏa mãn ĐK.

Vậy nghiệm của PT (3) là $x = \dfrac{\pi}{4} + \dfrac{k\pi}{2}$; $x = \dfrac{\pi}{20} + \dfrac{k\pi}{10}$ ($k \in \mathbb{Z}$). $\blacksquare$

**Thí dụ 4.** *Giải phương trình*

$$\frac{\cos x}{\cos 3x} - \frac{\cos 5x}{\cos x} + 8\sin^2 2\left(x + \frac{17\pi}{4}\right) = 4(\cos 2x + 1). \qquad (4)$$

**Lời giải.** ĐK $\cos 3x \ne 0 \Leftrightarrow x \ne \dfrac{\pi}{6} + m \cdot \dfrac{\pi}{3}$ ($m \in \mathbb{Z}$).

Ta có

$$-8\sin^2 2\left(x + \frac{17\pi}{4}\right) + 4(\cos 2x + 1) = -8\cos^2 2x + 4\cos 2x + 4 = 4\cos 2x - 4\cos 4x = 8\sin x \sin 3x.$$

Do đó PT (4) $\Leftrightarrow \cos^2 x - \cos 5x \cos 3x = 8\sin x \cos x \sin 3x \cos 3x$

$$\Leftrightarrow \frac{1 + \cos 2x}{2} - \frac{\cos 8x + \cos 2x}{2} = 2\sin 2x \sin 6x$$

$$\Leftrightarrow 1 - \cos 8x = 4\sin 6x \sin 2x \Leftrightarrow 1 - \cos 8x = 2(\cos 4x - \cos 8x) \Leftrightarrow 2\cos 4x(\cos 4x - 1) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} \cos 4x = 0 \\ \cos 4x = 1 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = \dfrac{\pi}{8} + \dfrac{k\pi}{4} \quad (a) \\ x = \dfrac{k\pi}{2} \quad (b) \end{array}\right.$$

*Đối chiếu ĐK:*
- Nhận thấy $\dfrac{\pi}{8} + \dfrac{k\pi}{4} = \dfrac{\pi}{6} + \dfrac{m\pi}{3} \Leftrightarrow 6k - 8m = 1$ không có nghiệm nguyên. Suy ra, nghiệm $(a)$ thỏa mãn ĐK.
- Nghiệm $(b)$ bị loại với $k, m \in \mathbb{Z}$ sao cho
  $$\frac{k\pi}{2} = \frac{\pi}{6} + \frac{m\pi}{3} \Leftrightarrow 3k - 2m = 1 \Leftrightarrow \begin{cases} k = 1 - 2t \\ m = 1 - 3t \end{cases} \quad (t \in \mathbb{Z}).$$
  Suy ra với $k$ chẵn, tức là $x = l\pi$ ($l \in \mathbb{Z}$), nghiệm của PT (4) là $x = \dfrac{\pi}{8} + k\dfrac{\pi}{4}$; $x = l\pi$ ($k, l \in \mathbb{Z}$). $\blacksquare$

---

### BÀI TẬP

Để kết thúc bài viết, xin mời các bạn hãy giải các phương trình sau:

1. $\tan^2 2x \tan^2 3x \tan 5x = \tan^2 2x - \tan^2 3x + \tan 5x$.
2. $|\cos x + 2\cos 2x - \cos 3x| = 1 + 2\sin x - \cos 2x$.
3. $\tan 4x + \tan x = 2\tan 3x$.
4. $2\sin 3x - \dfrac{1}{\sin x} = 2\cos 3x + \dfrac{1}{\cos x}$.
5. $\sqrt{\cos 2x} + \sqrt{1 - \sin 2x} = 2\sqrt{\sin x - \cos x}$.
6. $\dfrac{3(\cos 2x + \cot 2x)}{\cot 2x - \cos 2x} = 2(\sin x + \cos x)^2$.
7. $\dfrac{(\sqrt{3} - \tan x)(\cos x - \sin 2x)}{(2\cos^2 x + \sin x - 1)(1 + \sqrt{3}\tan x)} = \sqrt{3}\tan\left(\dfrac{\pi}{6} - x\right)\tan\left(\dfrac{\pi}{3} + x\right)\tan\left(\dfrac{\pi}{3} - x\right)$.
