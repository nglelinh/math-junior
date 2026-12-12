---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 21 & Bài dịch số 18"
slug: 15-tieng-anh-qua-cac-bai-toan-bai-so-21
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phụ Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội), Hồ Hải (Hà Nội)"
issue: 480
month: "06"
year: 2017
magazine_pages: "38"
pages: [40]
lang: vi
permalink: /thtt/480/15-tieng-anh-qua-cac-bai-toan-bai-so-21/
---

## Bài số 21

**Problem.** *Construct a function such that its graph has $4$ (and only $4$) following asymptotes: $y = -3$; $y = 2$; $x = 0$; and $x = 1$.*

**Solution.** We will construct a function as follows

$$f(x) = \begin{cases} 2 & \text{if } x \ge 1 \\ -3 & \text{if } x \le 0 \\ \ldots & \text{otherwise.} \end{cases}$$

It is clear that $\lim\limits_{x \to +\infty} f(x) = 2$ and $\lim\limits_{x \to -\infty} f(x) = -3$. Then by definition, its graph will have $2$ horizontal asymptotes $y = -3$ and $y = 2$. We now focus on "vertical asymptotes". We will use the trigonometry function $y = \tan x$, $-\dfrac{\pi}{2} < x < \dfrac{\pi}{2}$ since its graph has vertical asymptotes $x = -\dfrac{\pi}{2}$ and $x = \dfrac{\pi}{2}$ which are similar to the requirements. We need to change from $\left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right)$ to $(0; 1)$. To do that, we replace $y = \tan x$ by $y = \tan\pi(x - 0{.}5)$. We multiply by $\pi$ to adjust the period from $\pi$ to $1$ and we subtract $0{.}5$ to shift the graph to the right $0{.}5$ unit. Therefore, the following function

$$f(x) = \begin{cases} 2 & \text{if } x \ge 1 \\ -3 & \text{if } x \le 0 \\ \tan\pi(x - 0{.}5) & \text{otherwise} \end{cases}$$

will satisfy the requirements.

**Question.** Can we construct a function $f(x)$ such that its graph on $[0; 1]$ has infinitely many vertical asymptotes?

### Từ vựng

| Tiếng Anh | Tiếng Việt |
|---|---|
| *graph* | đồ thị của hàm số |
| *asymptote* | tiệm cận |
| *horizontal asymptote* | đường tiệm cận ngang |
| *vertical asymptote* | đường tiệm cận đứng |
| *trigonometry function* | hàm số lượng giác |
| *period* | chu kỳ (hàm số) |

*Nguyễn Phụ Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội)*

## Bài dịch số 18

**Bài toán.** *Tính tích phân $I = \displaystyle\int_{\frac{1}{4}}^{\frac{3}{4}} \dfrac{dx}{\sqrt{x - x^2}}$.*

**Lời giải.** Chúng ta sử dụng phương pháp biến đổi biến số. Ta cần xử lý phần "căn thức", cụ thể là biến đổi $\sqrt{x - x^2} = \sqrt{x(1 - x)}$. Dạng của căn thức và khoảng thay đổi $\left[\dfrac{1}{4}; \dfrac{3}{4}\right]$ của $x$ gợi cho ta cách đặt $x = \sin^2(t)$, với $t \in \left[\dfrac{\pi}{6}; \dfrac{\pi}{3}\right]$. Với phép biến đổi này thì $dx = 2\sin(t)\cos(t)\,dt$, từ đó

$$I = \int_{\frac{\pi}{6}}^{\frac{\pi}{3}} \frac{2\sin(t)\cos(t)\,dt}{\sqrt{\sin^2(t)(1 - \sin^2(t))}} = \int_{\frac{\pi}{6}}^{\frac{\pi}{3}} \frac{2\sin(t)\cos(t)\,dt}{|\sin(t)| \cdot |\cos(t)|} = \int_{\frac{\pi}{6}}^{\frac{\pi}{3}} \frac{2\sin(t)\cos(t)\,dt}{\sin(t)\cos(t)} = 2\left(\frac{\pi}{3} - \frac{\pi}{6}\right) = \frac{\pi}{3}$$

(chú ý rằng do ta chọn $t \in \left[\dfrac{\pi}{6}; \dfrac{\pi}{3}\right]$, nên cả hai giá trị $\sin(t)$ và $\cos(t)$ đều dương).

*Lưu ý.* Chúng ta có thể sử dụng kỹ thuật "thêm bớt để thành một bình phương" sau đó sử dụng phương pháp đổi biến số để quy tích phân ban đầu về dạng $\displaystyle\int \dfrac{dt}{\sqrt{1 - t^2}}$ và có thể tính tích phân này thông qua $\sin^{-1}(t)$.

*Nhận xét.* Tòa soạn tuyên dương các bạn có bài dịch tốt, gửi bài sớm đến từ Hà Nội, Hải Dương, Nam Định, Thừa Thiên Huế, Bến Tre. *(Hồ Hải, Hà Nội)*
