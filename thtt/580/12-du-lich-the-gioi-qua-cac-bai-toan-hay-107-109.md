---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài toán 107 – Đề bài toán 109)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-107-109"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 580
month: 10
year: 2025
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/580/du-lich-the-gioi-qua-cac-bai-toan-hay-107-109/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/580/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải Bài toán 107 (Belarus 1999)

**Đề bài.** Cho hai dãy số thực $$(x_n)$$ và $$(y_n)$$ xác định bởi $$x_1 = y_1 = \sqrt{3}$$ và với mọi $$n \ge 1$$:

$$x_{n+1} = x_n + \sqrt{1 + x_n^2}, \qquad y_{n+1} = \frac{y_n}{1 + \sqrt{1 + y_n^2}}.$$

Chứng minh rằng $$2 < x_n y_n < 3$$ với mọi $$n > 1$$.

**Lời giải.**

### Cách 1 (Đổi biến truy hồi)
Đặt $$z_n = \frac{1}{y_n}$$. Quan hệ truy hồi của $$(y_n)$$ trở thành:

$$z_{n+1} = \frac{1 + \sqrt{1 + \frac{1}{z_n^2}}}{\frac{1}{z_n}} = z_n + \sqrt{1 + z_n^2}.$$

Ta có $$z_2 = z_1 + \sqrt{1 + z_1^2} = \frac{1}{\sqrt{3}} + \frac{2}{\sqrt{3}} = \sqrt{3} = x_1$$. Vì $$(x_n)$$ và $$(z_n)$$ thỏa mãn cùng công thức truy hồi nên $$z_n = x_{n-1}$$ với mọi $$n > 1$$. Do đó:

$$x_n y_n = \frac{x_n}{z_n} = \frac{x_n}{x_{n-1}} = 1 + \sqrt{1 + \frac{1}{x_{n-1}^2}}.$$

- Vì $$\sqrt{1 + x_{n-1}^2} > x_{n-1}$$ nên $$x_n > 2x_{n-1} \implies x_n y_n > 2$$.
- Vì $$(x_n)$$ tăng nên với $$n > 1$$ ta có $$x_{n-1}^2 \ge x_1^2 = 3 > \frac{1}{3}$$, suy ra $$4x_{n-1}^2 > 1 + x_{n-1}^2 \implies 2x_{n-1} > \sqrt{1 + x_{n-1}^2} \implies x_n < 3x_{n-1} \implies x_n y_n < 3$$.

### Cách 2 (Lượng giác hóa)
Đặt $$x_n = \cot\theta_n$$ với $$0^\circ < \theta_n < 90^\circ$$. Khi đó:

$$x_{n+1} = \cot\theta_n + \sqrt{1 + \cot^2\theta_n} = \frac{1 + \cos\theta_n}{\sin\theta_n} = \cot\frac{\theta_n}{2}.$$

Từ $$x_1 = \sqrt{3}$$ suy ra $$\theta_1 = 30^\circ$$, do đó $$\theta_n = \frac{30^\circ}{2^{n-1}}$$. Tính tương tự cho $$(y_n)$$ thu được $$y_n = \tan(2\theta_n) = \frac{2\tan\theta_n}{1 - \tan^2\theta_n}$$, suy ra:

$$x_n y_n = \cot\theta_n \cdot \frac{2\tan\theta_n}{1 - \tan^2\theta_n} = \frac{2}{1 - \tan^2\theta_n}.$$

Với $$n > 1$$ thì $$0^\circ < \theta_n < 30^\circ \implies 0 < \tan^2\theta_n < \frac{1}{3}$$, từ đó $$2 < x_n y_n < 3$$.

*(Phụ trách: Như Hoàng, Hà Nội.)*

## Đề Bài toán 109

**Bài toán 109.** Xác định tất cả các số có ba chữ số, chia hết cho $$11$$, sao cho thương số trong phép chia số đó cho $$11$$ bằng tổng các bình phương các chữ số của số ấy.

*(Khánh Hữu, Hà Nội — Hạn gửi lời giải: trước ngày 30/11/2025.)*
