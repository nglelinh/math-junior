---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 33 & Bài dịch số 30"
slug: 12-tieng-anh-qua-cac-bai-toan-bai-so-33
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan, Hồ Hải"
issue: 492
month: "06"
year: 2018
magazine_pages: "42"
pages: [44]
lang: vi
permalink: /thtt/492/12-tieng-anh-qua-cac-bai-toan-bai-so-33/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/photos/header-tieng-anh.webp' | relative_url }}" alt="Tiếng Anh qua các bài toán">
</figure>

## Bài số 33

**Problem.** *Find the vertical asymptotes of the graph $(C)$ of the function $y = \dfrac{1}{x \sin\frac{1}{x}}$.*

**Solution.** All the solutions of the equation $x \sin\dfrac{1}{x} = 0$ are $x = 0$ or $x = \dfrac{1}{k\pi}$, $k \in \mathbb{Z}^*$. Therefore we can see that the possible vertical asymptotes are $x = 0$ or $x = \dfrac{1}{k\pi}$, $k \in \mathbb{Z}^*$.

The line $x = 0$ cannot be a vertical asymptote of $(C)$. Consider the following sequence

$$x_n = \frac{1}{\frac{\pi}{2} + 2n\pi}.$$

This sequence tends to $0^+$, and the corresponding sequence

$$y_n = \frac{\frac{\pi}{2} + 2n\pi}{\sin\left(\frac{\pi}{2} + 2n\pi\right)} \to +\infty.$$

On the other hand, if we choose

$$x_n = \frac{1}{-\frac{\pi}{2} + 2n\pi},$$

which also tends to $0^+$, the corresponding sequence

$$y_n = \frac{-\frac{\pi}{2} + 2n\pi}{\sin\left(-\frac{\pi}{2} + 2n\pi\right)} \to -\infty.$$

Hence the limit does not exist when $x$ tends to $0$ on the right. Similarly for the left. Now we prove that all the remaining lines are actually the vertical asymptotes of $(C)$. Let us consider the case $x = \dfrac{1}{\pi}$. We have

$$\lim_{x \to \left(\frac{1}{\pi}\right)^+} y = \lim_{x \to \left(\frac{1}{\pi}\right)^+} \frac{\pi}{\sin\left(\frac{1}{x}\right)} = +\infty.$$

Notice that the denominator tends to $0$ but is always positive and therefore the limit is positive infinity. Similarly for the other vertical lines. In conclusion, all the vertical asymptotes of $(C)$ are $x = \dfrac{1}{k\pi}$, $k \in \mathbb{Z}^*$.

### Từ vựng

- **Asymptote**: tiệm cận
- **Vertical asymptote**: tiệm cận đứng
- **Tend to**: tiến tới (giới hạn)

*(Translated by Nguyen Phu Hoang Lan — College of Science, Vietnam National University, Hanoi)*

---

## Bài dịch số 30

**Bài toán.** Cho một hình trụ có độ dài đường cao bằng $2$, bán kính đáy bằng $1$. $AB$ và $CD$ là các đường kính của hai đáy sao cho chúng vuông góc với nhau. Tính số đo góc giữa hai đường thẳng $AC$ và $BD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/figures/hinh-17-bai-dich-so-30-hinh-tru.svg' | relative_url }}" alt="Hình trụ trong hệ tọa độ Oxyz — Bài dịch số 30">
  <figcaption>Hệ tọa độ $Oxyz$ gắn với hình trụ trong Bài dịch số 30.</figcaption>
</figure>

**Lời giải.** Chọn hệ tọa độ $Oxyz$ như hình vẽ thì $A(0; -1; 0)$, $B(0; 1; 0)$, $C(1; 0; 2)$ và $D(-1; 0; 2)$. Khi đó

$$\overrightarrow{AC} = (1; 1; 2), \qquad \overrightarrow{DB} = (1; 1; -2).$$

Gọi $\alpha$ là góc tạo bởi $\overrightarrow{AC}$ và $\overrightarrow{DB}$ thì

$$\cos \alpha = \frac{\overrightarrow{AC}\cdot \overrightarrow{DB}}{\left|\overrightarrow{AC}\right|\cdot\left|\overrightarrow{DB}\right|} = -\frac{1}{3}.$$

Từ đó $\alpha = \arccos\left(-\dfrac{1}{3}\right) \approx 109{,}5^\circ$. Do đó số đo góc giữa hai đường thẳng $AC$ và $BD$ là $180^\circ - \arccos\left(-\dfrac{1}{3}\right) \approx 70{,}5^\circ$. $\square$

*Lưu ý:* Góc giữa hai đường thẳng có giá trị từ $0^\circ$ đến $90^\circ$. Góc giữa hai vectơ có giá trị từ $0^\circ$ đến $180^\circ$.

*Nhận xét (Hồ Hải, Hà Nội):* Các bạn có bài dịch tốt, gửi sớm: Bùi Văn Quyến, Nguyễn Thị Hương Giang (10 Toán 1, THPT chuyên Hưng Yên); Lê Ngô Nhật Huy (11A1, THPT Lạc Long Quân, TP. Bến Tre).
