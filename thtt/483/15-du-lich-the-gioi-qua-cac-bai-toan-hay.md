---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay"
slug: 15-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Vũ Đình Hòa, Như Hoàng, Ngô Văn Thái"
issue: 483
month: "09"
year: 2017
magazine_pages: "45–46"
pages: [47, 48]
lang: vi
permalink: /thtt/483/15-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

Kỳ này giới thiệu lời giải các bài tập đề nghị từ THTT số 481 (7/2017).

## Bài 3 *(Kỳ thi lần thứ 50 vô địch Czech và Slovak, 2000, vòng 1)*
*Giải hệ bất phương trình:*
$$\begin{cases} \sin x + \cos y \ge \sqrt{2} \\ \sin y + \cos z \ge \sqrt{2} \\ \sin z + \cos x \ge \sqrt{2}. \end{cases}$$

**Lời giải.** Cộng theo vế ba bất phương trình:
$$(\sin x + \cos x) + (\sin y + \cos y) + (\sin z + \cos z) \ge 3\sqrt{2}. \qquad (1)$$
- **Cách 1.** Với mọi $t \in \mathbb{R}$, $\sin t + \cos t = \sqrt{2}\sin\left(t + \frac{\pi}{4}\right) \le \sqrt{2}$, nên vế trái của $(1)$ không vượt quá $3\sqrt{2}$. Do đó mọi dấu bằng phải xảy ra: $x = \dfrac{\pi}{4} + 2k_1\pi$, $y = \dfrac{\pi}{4} + 2k_2\pi$, $z = \dfrac{\pi}{4} + 2k_3\pi$ ($k_i \in \mathbb{Z}$).
- **Cách 2.** Dùng $\sin t + \cos t \le |\sin t| + |\cos t| \le 2\sqrt{\dfrac{\sin^2 t + \cos^2 t}{2}} = \sqrt{2}$, suy ra dấu bằng tại $\sin x = \cos x = \sin y = \cos y = \sin z = \cos z = \dfrac{\sqrt{2}}{2}$.
- **Cách 3.** Chuyển vế và bình phương: $\sin^2 x \ge 2 - 2\cos y + \cos^2 y$ (và hai BĐT tương tự), cộng lại được $0 \ge (1-\sqrt{2}\cos x)^2 + (1-\sqrt{2}\cos y)^2 + (1-\sqrt{2}\cos z)^2$, kết hợp $\sin x, \sin y, \sin z \ge 0$.
- **Cách 4.** Bình phương trực tiếp ba BĐT rồi cộng lại cho $2(\sin x\cos y + \sin y\cos z + \sin z\cos x) \ge 3$, trong khi vế trái luôn $\le (\sin^2 x + \cos^2 y) + (\sin^2 y + \cos^2 z) + (\sin^2 z + \cos^2 x) = 3$.

## Bài 4 *(Kỳ thi lần thứ 27 vô địch Serbia, 2001, vòng 1)*
*Cho $\sqrt{x} - \dfrac{1}{y} = \sqrt{y} - \dfrac{1}{z} = \sqrt{z} - \dfrac{1}{x}$. Chứng minh $x = y = z$.*

**Lời giải.**
- **Cách 1.** Từ đẳng thức đã cho:
  $$\frac{x-y}{\sqrt{x}+\sqrt{y}} = \frac{z-y}{yz} \quad (1), \qquad \frac{y-z}{\sqrt{y}+\sqrt{z}} = \frac{x-z}{xz} \quad (2), \qquad \frac{z-x}{\sqrt{z}+\sqrt{x}} = \frac{y-x}{xy} \quad (3).$$
  Đặt $A = (x-y)(y-z)(z-x)$ rồi nhân $(1), (2), (3)$ theo vế:
  $$A\left[\frac{1}{(\sqrt{x}+\sqrt{y})(\sqrt{y}+\sqrt{z})(\sqrt{z}+\sqrt{x})} + \frac{1}{x^2 y^2 z^2}\right] = 0 \Rightarrow A = 0.$$
  Suy ra có hai số bằng nhau, thay lại vào giả thiết được $x = y = z$.
- **Cách 2.** Nếu $y > z$ thì $(1) \Rightarrow y > x$, $(3) \Rightarrow z > x$, nhưng $(2) \Rightarrow z > y$ (mâu thuẫn). Tương tự loại $y < z$. Vậy $x = y = z$.
*(Vũ Đình Hòa; ghi nhận Hoàng Minh Dũng — Quảng Bình và Trương Quang An — Quảng Ngãi có lời giải tốt)*

## Bài tập đề nghị *(Ngô Văn Thái, GV THPT Phạm Quang Thẩm, Vũ Thư, Thái Bình)*

- **Bài 9.** Gọi $a, b, c$ là ba cạnh của tam giác có diện tích $S$. Chứng minh $a^2 + b^2 + c^2 \ge 4\sqrt{3}S$.
- **Bài 10.** Cho $x, y, z > 0$. Chứng minh:
  $$\frac{x}{\sqrt{x^2+8yz}} + \frac{y}{\sqrt{y^2+8zx}} + \frac{z}{\sqrt{z^2+8xy}} \ge 1.$$
