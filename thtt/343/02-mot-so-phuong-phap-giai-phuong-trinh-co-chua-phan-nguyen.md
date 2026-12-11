---
layout: thtt_article
title: "Một số phương pháp giải phương trình có chứa phần nguyên"
slug: "02-mot-so-phuong-phap-giai-phuong-trinh-co-chua-phan-nguyen"
section: "Dành cho Trung học cơ sở"
author: "Trần Hà (GV THCS Tam Đa, Vĩnh Bảo, Hải Phòng)"
issue: 343
month: "01"
year: 2006
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/343/02-mot-so-phuong-phap-giai-phuong-trinh-co-chua-phan-nguyen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong các kì thi học sinh giỏi cấp THCS, chúng ta thường gặp những bài toán liên quan đến phần nguyên, chẳng hạn như: tính phần nguyên, chứng minh đẳng thức, bất đẳng thức, giải phương trình có chứa phần nguyên...

Không ít bạn còn nhiều lúng túng khi giải phương trình có chứa phần nguyên. Trong bài viết này, chúng tôi trao đổi cùng các bạn yêu toán một số phương pháp thường dùng để giải phương trình có chứa phần nguyên. Hi vọng sẽ đem lại đôi điều bổ ích cho các bạn.

### Phương pháp 1. Dùng định nghĩa để khử dấu phần nguyên

$$[x] = n \Leftrightarrow \begin{cases} n \in \mathbb{Z} \\ n \le x < n + 1 \end{cases} \Leftrightarrow \begin{cases} n \in \mathbb{Z} \\ 0 \le x - n < 1. \end{cases}$$

**Ví dụ 1.** *Giải phương trình*

$$\left[\frac{3x+1}{5}\right] = 2x - 1 \qquad (1)$$

**Lời giải.**

$$(1) \Leftrightarrow \begin{cases} 2x - 1 \in \mathbb{Z} \\ 0 \le \dfrac{3x+1}{5} - 2x + 1 < 1 \end{cases} \Leftrightarrow \begin{cases} 2x - 1 \in \mathbb{Z} \\ 0 \le \dfrac{-7x+6}{5} < 1 \end{cases} \Leftrightarrow \begin{cases} 2x - 1 \in \mathbb{Z} \\ 0 \le -7x + 6 < 5 \end{cases}$$

$$\Leftrightarrow \begin{cases} 2x - 1 \in \mathbb{Z} \\ \dfrac{6}{7} \ge x > \dfrac{1}{7} \end{cases} \Leftrightarrow x = \frac{1}{2}.$$

Vậy nghiệm của (1) là $x = \dfrac{1}{2}$.

**Ví dụ 2.** *Tìm nghiệm nguyên của phương trình:*

$$\left[\frac{x}{2}\right] + \left[\frac{x}{3}\right] = 17 \qquad (2)$$

**Lời giải.** Ta có

$$\begin{cases} 0 \le \dfrac{x}{2} - \left[\dfrac{x}{2}\right] < 1 \\ 0 \le \dfrac{x}{3} - \left[\dfrac{x}{3}\right] < 1 \end{cases} \Rightarrow 0 \le \frac{x}{2} + \frac{x}{3} - \left(\left[\frac{x}{2}\right] + \left[\frac{x}{3}\right]\right) < 2$$

$$\Rightarrow 0 \le \frac{5x}{6} - 17 < 2 \Rightarrow 102 \le 5x < 114 \Rightarrow \frac{102}{5} \le x < \frac{114}{5}.$$

Kết hợp với $x \in \mathbb{Z}$, ta được $x = 21$; $x = 22$.  
Thử lại: $x = 21$ thỏa mãn.  
Vậy nghiệm nguyên của (2) là $x = 21$.

**Ví dụ 3.** *Giải phương trình*

$$[x]^2 - 2[x] - 3 = 0 \qquad (3)$$

**Lời giải.** $(3) \Leftrightarrow [x]([x] - 2) = 3 \Leftrightarrow [x] = 3$ hoặc $[x] = -1$ (vì $[x] > [x] - 2$).

- Nếu $[x] = 3 \Leftrightarrow 3 \le x < 4$.
- Nếu $[x] = -1 \Leftrightarrow -1 \le x < 0$.

Vậy nghiệm của (3) là: $3 \le x < 4$; $-1 \le x < 0$.

### Phương pháp 2. Đặt ẩn phụ để khử dấu phần nguyên

**Ví dụ 4.** *Giải phương trình*

$$\left[\frac{7x-5}{3}\right] = \frac{16x+3}{5} \qquad (4)$$

**Lời giải.** Đặt $\dfrac{16x+3}{5} = y$ ($y \in \mathbb{Z}$), ta có

$$\Rightarrow x = \frac{5y-3}{16} \Rightarrow \frac{7x-5}{3} = \frac{35y-101}{48}.$$

Do đó

$$\left[\frac{35y-101}{48}\right] = y \Leftrightarrow 0 \le \frac{35y-101}{48} - y < 1 \Leftrightarrow 0 \le -13y - 101 < 48 \Leftrightarrow -\frac{101}{13} \ge y > -\frac{149}{13}$$

$$\Leftrightarrow y = -8; -9; -10; -11 \quad (\text{do } y \in \mathbb{Z}).$$

- Với $y = -8$ thì $\dfrac{16x+3}{5} = -8 \Leftrightarrow x = -\dfrac{43}{16}$.
- Với $y = -9$ thì $\dfrac{16x+3}{5} = -9 \Leftrightarrow x = -3$.
- Với $y = -10$ thì $\dfrac{16x+3}{5} = -10 \Leftrightarrow x = -\dfrac{53}{16}$.
- Với $y = -11$ thì $\dfrac{16x+3}{5} = -11 \Leftrightarrow x = -\dfrac{58}{16}$.

Vậy tập nghiệm của (4) là $\left\{-\dfrac{58}{16}, -\dfrac{53}{16}, -\dfrac{43}{16}, -3\right\}$.

**Ví dụ 5.** *Giải phương trình*

$$x^2 - 6[x] + 5 = 0 \qquad (5)$$

**Lời giải.** Đặt $[x] = y$ ($y \in \mathbb{Z}$) thì từ (5) ta có $6y = x^2 + 5$. Suy ra $y > 0$. Lại có $y \le x < y + 1$ nên

$$y^2 + 5 \le x^2 + 5 < y^2 + 2y + 6 \Leftrightarrow y^2 + 5 \le 6y < y^2 + 2y + 6 \Leftrightarrow \begin{cases} y^2 - 6y + 5 \le 0 \\ y^2 - 4y + 6 > 0 \end{cases} \Leftrightarrow 1 \le y \le 5.$$

Do $y \in \mathbb{Z}$ và $1 \le y \le 5$ nên $y \in \{1, 2, 3, 4, 5\}$.

- Với $y = 1$ thì $\begin{cases} [x] = 1 \\ x^2 = 1 \end{cases} \Leftrightarrow x = 1$.
- Với $y = 2$ thì $\begin{cases} [x] = 2 \\ x^2 = 7 \end{cases} \Leftrightarrow \begin{cases} 2 \le x < 3 \\ x = \pm\sqrt{7} \end{cases} \Leftrightarrow x = \sqrt{7}$.
- Với $y = 3$ thì $\begin{cases} [x] = 3 \\ x^2 = 13 \end{cases} \Leftrightarrow \begin{cases} 3 \le x < 4 \\ x = \pm\sqrt{13} \end{cases} \Leftrightarrow x = \sqrt{13}$.
- Với $y = 4$ thì $\begin{cases} [x] = 4 \\ x^2 = 19 \end{cases} \Leftrightarrow \begin{cases} 4 \le x < 5 \\ x = \pm\sqrt{19} \end{cases} \Leftrightarrow x = \sqrt{19}$.
- Với $y = 5$ thì $\begin{cases} [x] = 5 \\ x^2 = 25 \end{cases} \Leftrightarrow x = 5$.

Vậy tập nghiệm của (5) là $\{1, \sqrt{7}, \sqrt{13}, \sqrt{19}, 5\}$.

### Phương pháp 3. Xét khoảng các giá trị của biến để khử dấu phần nguyên

Với chú ý rằng: Nếu $x \ge y$ thì $[x] \ge [y]$.

**Ví dụ 6.** *Giải phương trình*

$$x^4 = 2x^2 + [x] \qquad (6)$$

**Lời giải.** $(6) \Leftrightarrow [x] = x^2(x^2 - 2)$. Ta xét các trường hợp sau:

- Nếu $x^2 = 2$ thì $\begin{cases} x = \pm\sqrt{2} \\ [x] = 0 \end{cases} \Leftrightarrow$ không tồn tại $x$.
- Nếu $x^2 < 2$ thì $\begin{cases} -\sqrt{2} < x < \sqrt{2} \\ [x] \le 0 \end{cases} \Leftrightarrow [x] = 0$ hoặc $-1$.
  - Với $[x] = 0$ thì $\begin{cases} x^2(x^2 - 2) = 0 \\ 0 \le x < 1 \end{cases} \Leftrightarrow x = 0$.
  - Với $[x] = -1$ thì $\begin{cases} x^4 - 2x^2 + 1 = 0 \\ -1 \le x < 0 \end{cases} \Leftrightarrow x = -1$.
- Nếu $x^2 > 2$ thì $\begin{cases} x > \sqrt{2} \text{ hoặc } x < -\sqrt{2} \\ [x] > 0 \end{cases} \Leftrightarrow x > \sqrt{2}$.

Suy ra $1 \le [x] \le x$, do đó

$$[x] = x^2(x^2 - 2) \ge [x]^2([x]^2 - 2) \Leftrightarrow [x]([x]^2 - 2) \le 1 \Rightarrow [x] = 1.$$

Từ đó $x^4 - 2x^2 - 1 = 0$, suy ra $x = \sqrt{1 + \sqrt{2}}$ (do $[x] = 1$). Giá trị này thuộc khoảng đang xét.

Vậy tập nghiệm của (6) là $\{-1, 0, \sqrt{1 + \sqrt{2}}\}$.

### Bài tập tự luyện

*Xin mời các bạn tự thử sức mình để giải các phương trình sau:*

a) $\left[\dfrac{2 - 5x}{4}\right] = -x$;  
b) $\left[\dfrac{2x - 1}{3}\right] = \left[\dfrac{x + 1}{2}\right]$;  
c) $\left[\dfrac{1 - x}{2}\right] + \left[1 - \dfrac{x}{2}\right] = \dfrac{1 - 3x}{8}$;  
d) $1 - [x + 1] = \dfrac{[x] - x}{[x - 1]}$;  
e) $x^4 - 3x^2 - [x] = 0$.
