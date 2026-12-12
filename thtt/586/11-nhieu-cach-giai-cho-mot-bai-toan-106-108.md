---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 106 – Đề bài toán 108)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-106-108"
section: "Nhiều cách giải cho một bài toán"
author: "Phù Du – Khánh Bình – Nguyễn Tri Phương"
issue: 586
month: 4
year: 2026
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/586/nhieu-cach-giai-cho-mot-bai-toan-106-108/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 106

**BÀI TOÁN 106.** *Chứng minh rằng trong tam giác $ABC$ ta luôn có:*

$$\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \le \frac{1}{8}.$$

### Lời giải

**Cách 1. Sử dụng công thức lượng giác**

Biến đổi trực tiếp ta có:

$$\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \le \frac{1}{8} \Leftrightarrow \frac{1}{2}\left(\cos\frac{A - B}{2} - \cos\frac{A + B}{2}\right)\sin\frac{C}{2} \le \frac{1}{8}$$

$$\Leftrightarrow \cos\frac{A - B}{2}\sin\frac{C}{2} - \sin^2\frac{C}{2} \le \frac{1}{4} \quad \text{(luôn đúng)}.$$

Đẳng thức xảy ra khi:

$$\begin{cases} \sin\dfrac{C}{2} = \dfrac{1}{2}\cos\dfrac{A - B}{2} \\ \sin\dfrac{A - B}{2} = 0 \end{cases} \Leftrightarrow \begin{cases} \sin\dfrac{C}{2} = \dfrac{1}{2} \\ A = B \end{cases} \Leftrightarrow A = B = C = \frac{\pi}{3} \Leftrightarrow \triangle ABC \text{ đều.}$$

**Cách 2. Đánh giá từng nhân tử trong biểu thức ở vế trái của bất đẳng thức**

Ta có: $2\sin^2\dfrac{A}{2} = 1 - \cos A = 1 - \dfrac{b^2 + c^2 - a^2}{2bc}$.

Mặt khác $b^2 + c^2 \ge 2bc \Leftrightarrow b^2 + c^2 - a^2 \ge 2bc - a^2$ nên ta có:

$$1 - \frac{b^2 + c^2 - a^2}{2bc} \le 1 - \frac{2bc - a^2}{2bc} = \frac{a^2}{2bc}.$$

Suy ra $2\sin^2\dfrac{A}{2} \le \dfrac{a^2}{2bc}$ hay $\sin\dfrac{A}{2} \le \dfrac{a}{2\sqrt{bc}}$.

Tương tự: $\sin\dfrac{B}{2} \le \dfrac{b}{2\sqrt{ca}}$; $\sin\dfrac{C}{2} \le \dfrac{c}{2\sqrt{ab}}$.

Nhân các bất đẳng thức vế theo vế ta được: $\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \le \dfrac{1}{8}$ (đpcm). Đẳng thức xảy ra khi $a = b = c \Leftrightarrow \triangle ABC$ đều.

**Cách 3. Áp dụng định lí côsin kết hợp với biến đổi lượng giác đưa về bất đẳng thức đại số**

Ta có: $2\sin^2\dfrac{A}{2} = 1 - \cos A = 1 - \dfrac{b^2 + c^2 - a^2}{2bc} = \dfrac{a^2 - (b - c)^2}{2bc} \Rightarrow \sin\dfrac{A}{2} = \dfrac{1}{2}\sqrt{\dfrac{(a + b - c)(a + c - b)}{bc}}$.

Tương tự $\sin\dfrac{B}{2} = \dfrac{1}{2}\sqrt{\dfrac{(b + a - c)(b + c - a)}{ca}}$; $\sin\dfrac{C}{2} = \dfrac{1}{2}\sqrt{\dfrac{(c + b - a)(c + a - b)}{ab}}$.

Khi đó BĐT đã cho tương đương với: $(a + b - c)(b + c - a)(c + a - b) \le abc \quad (*)$.

Áp dụng BĐT Cauchy, ta có $(a + b - c)(b + c - a) \le \left(\dfrac{a + b - c + b + c - a}{2}\right)^2 = b^2$.

Tương tự $(b + c - a)(c + a - b) \le c^2$ và $(a + b - c)(c + a - b) \le a^2$.

Nhân các BĐT theo vế, ta được $(a + b - c)(b + c - a)(c + a - b) \le abc$ (đpcm). Đẳng thức xảy ra khi $a = b = c \Leftrightarrow \triangle ABC$ đều.

**Cách 4. Áp dụng BĐT Cauchy cho 3 số kết hợp với biến đổi lượng giác và tách số**

Ta có:

$$\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \le \left(\frac{\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2}}{3}\right)^3.$$

Ta sẽ chứng minh $P = \sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2} \le \dfrac{3}{2}$.

Thật vậy, ta có:

$$\begin{aligned}
P &= \sin\frac{A}{2} + \sin\frac{B}{2} + \cos\frac{A + B}{2} = \left(\sin\frac{A}{2} + \sin\frac{B}{2}\right) \cdot 1 + \cos\frac{A}{2}\cos\frac{B}{2} - \sin\frac{A}{2}\sin\frac{B}{2} \\
&\le \frac{1}{2}\left[\left(\sin\frac{A}{2} + \sin\frac{B}{2}\right)^2 + 1^2\right] + \frac{1}{2}\left(\cos^2\frac{A}{2} + \cos^2\frac{B}{2}\right) - \sin\frac{A}{2}\sin\frac{B}{2} \\
&\le \frac{1}{2}\left(\sin^2\frac{A}{2} + \cos^2\frac{A}{2}\right) + \frac{1}{2}\left(\sin^2\frac{B}{2} + \cos^2\frac{B}{2}\right) + \frac{1}{2} = \frac{1}{2} \cdot 1 + \frac{1}{2} \cdot 1 + \frac{1}{2} = \frac{3}{2}.
\end{aligned}$$

Do đó $\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \le \dfrac{1}{8}$ (đpcm). Đẳng thức xảy ra khi $A = B = C = 60^\circ \Leftrightarrow \triangle ABC$ đều.

**Cách 5. Nhân với biểu thức trung gian để đưa về bất đẳng thức mới**

Ta có:

$$\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \le \frac{1}{8} \Leftrightarrow 2\sin\frac{A}{2}\cos\frac{A}{2} \cdot 2\sin\frac{B}{2}\cos\frac{B}{2} \cdot 2\sin\frac{C}{2}\cos\frac{C}{2} \le \cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}.$$

Ta có $\sin A \sin B = \dfrac{1}{2}[\cos(A - B) - \cos(A + B)] = \dfrac{1}{2}[\cos(A - B) + \cos C]$.

Do $\cos(A - B) \le 1$ nên $\sin A \sin B \le \dfrac{1}{2}(1 + \cos C) = \cos^2\dfrac{C}{2}$.

Tương tự $\sin B \sin C \le \cos^2\dfrac{A}{2}$ và $\sin C \sin A \le \cos^2\dfrac{B}{2}$. Nhân các bất đẳng thức vế theo vế ta được $\sin A \sin B \sin C \le \cos\dfrac{A}{2}\cos\dfrac{B}{2}\cos\dfrac{C}{2}$ (đpcm). Đẳng thức xảy ra $\Leftrightarrow A = B = C \Leftrightarrow \triangle ABC$ đều.

**Cách 6. Biến đổi đưa về bất đẳng thức đại số, sử dụng kết quả $r = 4R\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}$**

Thật vậy, có:

$$r = \frac{S}{p} = \frac{abc}{4R \cdot \dfrac{a + b + c}{2}} = \frac{2R\sin A \cdot 2R\sin B \cdot 2R\sin C}{2R \cdot 2R(\sin A + \sin B + \sin C)} = \frac{2R \cdot 8\sin\dfrac{A}{2}\cos\dfrac{A}{2}\sin\dfrac{B}{2}\cos\dfrac{B}{2}\sin\dfrac{C}{2}\cos\dfrac{C}{2}}{4\cos\dfrac{A}{2}\cos\dfrac{B}{2}\cos\dfrac{C}{2}}.$$

Suy ra $r = 4R\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \quad (**)$. Do đó để chứng minh $\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \le \dfrac{1}{8}$ ta chứng minh $\dfrac{r}{R} \le \dfrac{1}{2}$. Thật vậy:

$$\frac{r}{R} = \frac{S}{p} \cdot \frac{4S}{abc} = \frac{4S^2}{pabc} = \frac{4p(p - a)(p - b)(p - c)}{pabc} = \frac{(a + b - c)(b + c - a)(c + a - b)}{2abc}.$$

Từ $(*)$ (theo cách 3), ta có $\dfrac{r}{R} \le \dfrac{abc}{2abc} = \dfrac{1}{2}$ (đpcm). Đẳng thức xảy ra $\Leftrightarrow a = b = c \Leftrightarrow \triangle ABC$ đều.

**Cách 7. Biến đổi lượng giác kết hợp với đặt ẩn phụ đưa về bất đẳng thức đại số**

Ta có $\sin\dfrac{A}{2} = \dfrac{\tan\dfrac{A}{2}}{\sqrt{1 + \tan^2\dfrac{A}{2}}}$ và $\tan\dfrac{A}{2}\tan\dfrac{B}{2} + \tan\dfrac{B}{2}\tan\dfrac{C}{2} + \tan\dfrac{C}{2}\tan\dfrac{A}{2} = 1$.

Đặt $a = \tan\dfrac{A}{2};\; b = \tan\dfrac{B}{2};\; c = \tan\dfrac{C}{2}$, khi đó bài toán trở thành: *Cho các số thực dương $a, b, c$ thỏa mãn $ab + bc + ca = 1$. Chứng minh rằng:* $\sqrt{1 + a^2}\sqrt{1 + b^2}\sqrt{1 + c^2} \ge 8abc \quad (***)$.

Ta có $(***) \Leftrightarrow (1 + a^2)(1 + b^2)(1 + c^2) \ge 64a^2b^2c^2$.

Do $1 + a^2 = ab + bc + ca + a^2 = (a + b)(a + c) \ge 2\sqrt{ab} \cdot 2\sqrt{ac} = 4a\sqrt{bc}$. Tương tự $1 + b^2 \ge 4b\sqrt{ca}$ và $1 + c^2 \ge 4c\sqrt{ab}$. Suy ra $(1 + a^2)(1 + b^2)(1 + c^2) \ge 64a^2b^2c^2$ (đpcm). Đẳng thức xảy ra $\Leftrightarrow a = b = c \Leftrightarrow \triangle ABC$ đều.

**Cách 8. Áp dụng hệ thức Euler $IO^2 = R^2 - 2Rr$**

Do $IO^2 \ge 0$ nên $R^2 - 2Rr \ge 0 \Leftrightarrow R \ge 2r \Leftrightarrow R \ge 2 \cdot 4R\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}$ (theo $(**)$) $\Leftrightarrow \sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \le \dfrac{1}{8}$ (đpcm). Đẳng thức xảy ra $\Leftrightarrow \triangle ABC$ đều.

*(Phù Du — Ninh Bình)*

*Nhận xét.* Tuyên dương các bạn đã đóng góp nhiều cách giải hay (Gia Lai, Hà Tĩnh, TP. Hồ Chí Minh, Hưng Yên).
*(Khánh Bình — Hà Nội)*

## Đề bài toán 108

*Mời các bạn gửi lời giải Bài toán 108 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 30/4/2026.*

**BÀI TOÁN 108.** *Giải phương trình nghiệm nguyên:*

$$x^2 + xy - 2y + 1 = 0.$$

*(Nguyễn Tri Phương — GV THCS Nhơn Mỹ, An Nhơn, Bình Định)*
