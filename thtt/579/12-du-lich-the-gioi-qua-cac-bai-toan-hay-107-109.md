---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Giải bài toán 107 – Đề bài toán 109)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-107-109"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu (Hà Nội)"
issue: 579
month: 9
year: 2025
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/579/du-lich-the-gioi-qua-cac-bai-toan-hay-107-109/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 107 (Korea 1995)

**Đề bài.** *Cho tam giác $$ABC$$ và các điểm $$L, M, N$$ lần lượt thuộc các cạnh $$BC, CA, AB$$. Gọi $$P, Q, R$$ lần lượt là giao điểm thứ hai của $$AL, BM, CN$$ với đường tròn ngoại tiếp $$\triangle ABC$$. Chứng minh rằng:*

$$\frac{AL}{LP} + \frac{BM}{MQ} + \frac{CN}{NR} \ge 9.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art12-fig01.svg' | relative_url }}" alt="Hình vẽ Bài toán 107 (Korea 1995)">
</figure>

Kí hiệu $$BC = a, CA = b, AB = c$$. Gọi $$A'$$ là trung điểm $$BC$$, $$P'$$ là điểm chính giữa cung $$BC$$, và $$D, D'$$ là hình chiếu của $$A, P$$ lên $$BC$$. Ta có:

$$\frac{AL}{LP} = \frac{AD}{PD'} \ge \frac{AD}{P'A'}.$$

Do đó tổng đạt giá trị nhỏ nhất khi $$P, Q, R$$ lần lượt là điểm chính giữa các cung $$BC, CA, AB$$, tức $$AL, BM, CN$$ là các đường phân giác trong. Khi đó $$BL = \frac{ac}{b + c}$$, $$CL = \frac{ab}{b + c}$$, và $$AL^2 = bc\left[1 - \left(\frac{a}{b + c}\right)^2\right]$$. Nhờ phương tích $$AL \cdot LP = BL \cdot LC = \frac{a^2 bc}{(b + c)^2}$$, ta có:

$$\frac{AL}{LP} = \frac{AL^2}{BL \cdot LC} = \frac{(b + c)^2 - a^2}{a^2} = \frac{(b + c)^2}{a^2} - 1.$$

Thiết lập tương tự cho hai phân thức còn lại rồi dùng bất đẳng thức $$x^2 + y^2 + z^2 \ge \frac{1}{3}(x + y + z)^2$$ kết hợp AM–GM:

$$\frac{AL}{LP} + \frac{BM}{MQ} + \frac{CN}{NR} = \sum_{\text{cyc}} \frac{(b + c)^2}{a^2} - 3 \ge \frac{1}{3}\left(\frac{b + c}{a} + \frac{c + a}{b} + \frac{a + b}{c}\right)^2 - 3 \ge \frac{1}{3} \cdot 6^2 - 3 = 9.$$

Đẳng thức xảy ra khi $$a = b = c$$.

*Phụ trách giải đáp:* Như Hoàng (Hà Nội). *(Hoan nghênh bạn Nguyễn Hùng Cường – Bình Định có lời giải đúng.)*

## Đề bài toán 109

**Bài toán 109.** *Giải hệ phương trình:*

$$\begin{cases} x + \dfrac{3x - y}{x^2 + y^2} = 3 \\[8pt] y - \dfrac{x + 3y}{x^2 + y^2} = 0. \end{cases}$$

*Người đề xuất:* Khánh Hữu (Hà Nội). *(Hạn gửi lời giải: trước ngày 30/10/2025.)*
