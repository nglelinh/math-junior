---
layout: thtt_article
title: "Sử dụng linh hoạt tính chất của giá trị tuyệt đối trong bài toán cực trị"
slug: "01-su-dung-linh-hoat-tinh-chat-cua-gia-tri-tuyet-doi-trong-bai-toan-cuc-tri"
section: "Dành cho Trung học cơ sở"
author: "Phạm Văn Binh (GV THCS CLC Vũ Hữu, Bình Giang, Hải Dương)"
issue: 463
month: "01"
year: 2016
magazine_pages: "1–2, tiếp tr. 3"
pages: "1–3"
lang: vi
permalink: /thtt/463/01-su-dung-linh-hoat-tinh-chat-cua-gia-tri-tuyet-doi-trong-bai-toan-cuc-tri/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/463/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

## A. Một số tính chất của giá trị tuyệt đối

- $|x| = x$ nếu $x \ge 0$ và $|x| = -x$ nếu $x \le 0$ $\quad (1)$
- $|x| = |-x|$ $\quad (2)$
- $|x| \ge 0$, đẳng thức xảy ra $\Leftrightarrow x = 0$ $\quad (3)$
- $|x| \ge x$, đẳng thức xảy ra $\Leftrightarrow x \ge 0$ $\quad (4)$

## B. Minh họa về sử dụng linh hoạt tính chất của giá trị tuyệt đối trong bài toán cực trị

**Bài toán 1.** *Tìm giá trị nhỏ nhất của $A = |x + 3| + |x - 2| + 5$.*

**Lời giải.** Theo $(2)$ ta có $A = |x + 3| + |2 - x| + 5$.

Theo $(4)$ ta có:
- $|x + 3| \ge x + 3$, đẳng thức xảy ra khi $x \ge -3$;
- $|2 - x| \ge 2 - x$, đẳng thức xảy ra khi $x \le 2$.

Suy ra $A \ge x + 3 + 2 - x + 5 = 10$.

Vậy $\min A = 10$, khi $-3 \le x \le 2$.

**Bài toán 2.** *Tìm giá trị nhỏ nhất của $B = |x + 3| + |x - 1| + |x - 4| - 3$.*

**Lời giải.** Theo $(2)$ ta có $B = |x + 3| + |x - 1| + |4 - x| - 3$.

Theo $(3)$ ta có $|x - 1| \ge 0$, đẳng thức xảy ra khi $x = 1$.

Theo $(4)$ ta có:
- $|x + 3| \ge x + 3$, đẳng thức xảy ra khi $x \ge -3$;
- $|4 - x| \ge 4 - x$, đẳng thức xảy ra khi $x \le 4$.

Suy ra $B \ge x + 3 + 0 + 4 - x - 3 = 4$.

Vậy $\min B = 4$, khi $x = 1$.

**Bài toán 3.** *Tìm giá trị nhỏ nhất của $C = |x - a_1| + |x - a_2| + \dots + |x - a_n| + 10$ với $a_1 < a_2 < \dots < a_n$.*

**Lời giải.**

- *Trường hợp $n = 2k$.* Theo $(2)$ ta có:

$$C = |x - a_1| + |x - a_2| + \dots + |x - a_k| + |a_{k+1} - x| + |a_{k+2} - x| + \dots + |a_{2k} - x| + 10.$$

Theo $(4)$ ta có:
- $|x - a_i| \ge x - a_i$, đẳng thức xảy ra khi $x \ge a_i$, với mọi $i = 1, 2, 3, \dots, k$;
- $|a_{k+j} - x| \ge a_{k+j} - x$, đẳng thức xảy ra khi $x \le a_{k+j}$, với mọi $j = 1, 2, 3, \dots, k$.

Suy ra:

$$\begin{aligned}
C &\ge x - a_1 + x - a_2 + \dots + x - a_k + a_{k+1} - x + a_{k+2} - x + \dots + a_{2k} - x + 10 \\
  &= (a_{k+1} + a_{k+2} + \dots + a_{2k}) - (a_1 + a_2 + \dots + a_k) + 10.
\end{aligned}$$

Vậy $\min C = (a_{k+1} + a_{k+2} + \dots + a_{2k}) - (a_1 + a_2 + \dots + a_k) + 10$ khi $a_k \le x \le a_{k+1}$.

- *Trường hợp $n = 2k + 1$.* Theo $(2)$ ta có:

$$C = |x - a_1| + |x - a_2| + \dots + |x - a_k| + |x - a_{k+1}| + |a_{k+2} - x| + |a_{k+3} - x| + \dots + |a_{2k+1} - x| + 10.$$

Theo $(3)$ ta có $|x - a_{k+1}| \ge 0$, đẳng thức xảy ra khi $x = a_{k+1}$.

Theo $(4)$ ta có:
- $|x - a_i| \ge x - a_i$, đẳng thức xảy ra khi $x \ge a_i$, với mọi $i = 1, 2, 3, \dots, k$;
- $|a_{k+1+j} - x| \ge a_{k+1+j} - x$, đẳng thức xảy ra khi $x \le a_{k+1+j}$, với mọi $j = 1, 2, 3, \dots, k$.

Suy ra:

$$\begin{aligned}
C &\ge x - a_1 + x - a_2 + \dots + x - a_k + 0 + a_{k+2} - x + a_{k+3} - x + \dots + a_{2k+1} - x + 10 \\
  &= (a_{k+2} + a_{k+3} + \dots + a_{2k+1}) - (a_1 + a_2 + \dots + a_k) + 10.
\end{aligned}$$

Vậy $\min C = (a_{k+2} + a_{k+3} + \dots + a_{2k+1}) - (a_1 + a_2 + \dots + a_k) + 10$ khi $x = a_{k+1}$.

**Bài toán 4.** *Tìm giá trị nhỏ nhất của $D = |5x + 3| + |2x - 3| - x + 1$.*

**Lời giải.** Ta có:

$$D = |5x + 3| + |3 - 2x| - x + 1 = 2\left|x + \frac{3}{5}\right| + 3\left|x + \frac{3}{5}\right| + |3 - 2x| - x + 1.$$

Mặt khác:
- $2\left|x + \dfrac{3}{5}\right| \ge 0$, đẳng thức xảy ra khi $x = -\dfrac{3}{5}$;
- $3\left|x + \dfrac{3}{5}\right| \ge 3\left(x + \dfrac{3}{5}\right)$, đẳng thức xảy ra khi $x \ge -\dfrac{3}{5}$;
- $|3 - 2x| \ge 3 - 2x$, đẳng thức xảy ra khi $x \le \dfrac{3}{2}$.

Suy ra $D \ge 0 + 3\left(x + \dfrac{3}{5}\right) + 3 - 2x - x + 1 = \dfrac{29}{5}$.

Vậy $\min D = \dfrac{29}{5}$ khi $x = -\dfrac{3}{5}$.

**Bài toán 5.** *Tìm giá trị nhỏ nhất của $E = |4x + 3| + |5x - 7| + |2x - 9| - 15$.*

**Lời giải.** Ta có:

$$\begin{aligned}
E &= |4x + 3| + 5\left|x - \frac{7}{5}\right| + |9 - 2x| - 15 \\
  &= |4x + 3| + 2\left|x - \frac{7}{5}\right| + 3\left|x - \frac{7}{5}\right| + |9 - 2x| - 15 \\
  &= |4x + 3| + \left|\frac{14}{5} - 2x\right| + \left|3x - \frac{21}{5}\right| + |9 - 2x| - 15.
\end{aligned}$$

Mặt khác:
- $\left|3x - \dfrac{21}{5}\right| \ge 0$, đẳng thức xảy ra khi $x = \dfrac{7}{5}$;
- $\left|\dfrac{14}{5} - 2x\right| \ge \dfrac{14}{5} - 2x$, đẳng thức xảy ra khi $x \le \dfrac{7}{5}$;
- $|4x + 3| \ge 4x + 3$, đẳng thức xảy ra khi $x \ge -\dfrac{3}{4}$;
- $|9 - 2x| \ge 9 - 2x$, đẳng thức xảy ra khi $x \le \dfrac{9}{2}$.

Suy ra $E \ge 4x + 3 + \dfrac{14}{5} - 2x + 0 + 9 - 2x - 15 = -\dfrac{1}{5}$.

Vậy $\min E = -\dfrac{1}{5}$ khi $x = \dfrac{7}{5}$.

**Bài toán 6.** *Tìm giá trị nhỏ nhất của $M = |x\sqrt{3} + 2| + |x\sqrt{5} - 7| + |x\sqrt{11} - 9|$.*

**Lời giải.** Ta có:

$$\begin{aligned}
M &= \sqrt{3}\left|x + \frac{2}{\sqrt{3}}\right| + \sqrt{5}\left|x - \frac{7}{\sqrt{5}}\right| + \sqrt{11}\left|x - \frac{9}{\sqrt{11}}\right| \\
  &= \sqrt{3}\left|x + \frac{2}{\sqrt{3}}\right| + \sqrt{3}\left|x - \frac{7}{\sqrt{5}}\right| + (\sqrt{5} - \sqrt{3})\left|x - \frac{7}{\sqrt{5}}\right| \\
  &\quad + (\sqrt{5} - \sqrt{3})\left|x - \frac{9}{\sqrt{11}}\right| + (\sqrt{11} - \sqrt{5} + \sqrt{3})\left|x - \frac{9}{\sqrt{11}}\right| \\
  &= \sqrt{3}\left|x + \frac{2}{\sqrt{3}}\right| + \sqrt{3}\left|\frac{7}{\sqrt{5}} - x\right| + (\sqrt{5} - \sqrt{3})\left|\frac{7}{\sqrt{5}} - x\right| \\
  &\quad + (\sqrt{5} - \sqrt{3})\left|x - \frac{9}{\sqrt{11}}\right| + (\sqrt{11} - \sqrt{5} + \sqrt{3})\left|x - \frac{9}{\sqrt{11}}\right|.
\end{aligned}$$

Mặt khác:
- $\left|x + \dfrac{2}{\sqrt{3}}\right| \ge x + \dfrac{2}{\sqrt{3}}$, đẳng thức xảy ra khi $x \ge -\dfrac{2}{\sqrt{3}}$;
- $\left|\dfrac{7}{\sqrt{5}} - x\right| \ge \dfrac{7}{\sqrt{5}} - x$, đẳng thức xảy ra khi $x \le \dfrac{7}{\sqrt{5}}$;
- $\left|x - \dfrac{9}{\sqrt{11}}\right| \ge x - \dfrac{9}{\sqrt{11}}$, đẳng thức xảy ra khi $x \ge \dfrac{9}{\sqrt{11}}$;
- $\left|x - \dfrac{9}{\sqrt{11}}\right| \ge 0$, đẳng thức xảy ra khi $x = \dfrac{9}{\sqrt{11}}$.

Suy ra:

$$M \ge \sqrt{3}\left(\frac{2}{\sqrt{3}} + \frac{7}{\sqrt{5}}\right) + (\sqrt{5} - \sqrt{3})\left(\frac{7}{\sqrt{5}} - \frac{9}{\sqrt{11}}\right) + 0 = 9 - \frac{9(\sqrt{5} - \sqrt{3})}{\sqrt{11}} = \frac{9(\sqrt{11} - \sqrt{5} + \sqrt{3})}{\sqrt{11}}.$$

Vậy $\min M = \dfrac{9(\sqrt{11} - \sqrt{5} + \sqrt{3})}{\sqrt{11}}$ khi $x = \dfrac{9}{\sqrt{11}}$.

**Bài toán 7.** *Tìm giá trị nhỏ nhất của $N = |x\sqrt{5} - 6| + |x\sqrt{2} + 1| + 2x + 1$.*

**Lời giải.** Ta có:

$$\begin{aligned}
N &= \sqrt{5}\left|x - \frac{6}{\sqrt{5}}\right| + \sqrt{2}\left|x + \frac{1}{\sqrt{2}}\right| + 2x + 1 \\
  &= (\sqrt{5} - 2)\left|x - \frac{6}{\sqrt{5}}\right| + 2\left|x - \frac{6}{\sqrt{5}}\right| + (\sqrt{5} - 2)\left|x + \frac{1}{\sqrt{2}}\right| + (\sqrt{2} - \sqrt{5} + 2)\left|x + \frac{1}{\sqrt{2}}\right| + 2x + 1 \\
  &= (\sqrt{5} - 2)\left|\frac{6}{\sqrt{5}} - x\right| + (\sqrt{5} - 2)\left|x + \frac{1}{\sqrt{2}}\right| + (\sqrt{2} - \sqrt{5} + 2)\left|x + \frac{1}{\sqrt{2}}\right| + 2\left|\frac{6}{\sqrt{5}} - x\right| + 2x + 1.
\end{aligned}$$

Mặt khác:
- $\left|\dfrac{6}{\sqrt{5}} - x\right| \ge \dfrac{6}{\sqrt{5}} - x$, đẳng thức xảy ra khi $x \le \dfrac{6}{\sqrt{5}}$;
- $\left|x + \dfrac{1}{\sqrt{2}}\right| \ge x + \dfrac{1}{\sqrt{2}}$, đẳng thức xảy ra khi $x \ge -\dfrac{1}{\sqrt{2}}$;
- $\left|x + \dfrac{1}{\sqrt{2}}\right| \ge 0$, đẳng thức xảy ra khi $x = -\dfrac{1}{\sqrt{2}}$.

Suy ra:

$$N \ge (\sqrt{5} - 2)\left(\frac{6}{\sqrt{5}} + \frac{1}{\sqrt{2}}\right) + 0 + \frac{12}{\sqrt{5}} + 1 = 6 - \frac{12}{\sqrt{5}} + \frac{\sqrt{5} - 2}{\sqrt{2}} + \frac{12}{\sqrt{5}} + 1 = \frac{7\sqrt{2} + \sqrt{5} - 2}{\sqrt{2}}.$$

Vậy $\min N = \dfrac{7\sqrt{2} + \sqrt{5} - 2}{\sqrt{2}}$ khi $x = -\dfrac{1}{\sqrt{2}}$.

## Bài tập vận dụng

Tìm giá trị nhỏ nhất của các biểu thức sau:

1. $A = |x + a_1| + |x + a_2| + \dots + |x + a_n| + 1000$ với $a_1 < a_2 < \dots < a_n$.
2. $B = |5x + 3| + |4x - 5| + 5$.
3. $C = |x + 3| + |3x + 5| + |4x + 1| + 5x + 2$.
4. $D = |2x + 3| + |3x + 4| + |4x + 5| - 6x + 5$.
5. $E = |\sqrt{5}x + 3| + |\sqrt{6}x + 7| + |\sqrt{7}x + 8| + \sqrt{2}$.
