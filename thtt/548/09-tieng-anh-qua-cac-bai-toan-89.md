---
layout: thtt_article
title: "Tiếng Anh qua các bài toán (Bài số 89 & Bài dịch số 87)"
slug: "09-tieng-anh-qua-cac-bai-toan-89"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Hồ Hải"
issue: 548
month: 2
year: 2023
magazine_pages: "42"
pages: "42"
lang: vi
permalink: /thtt/548/09-tieng-anh-qua-cac-bai-toan-89/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/photos/sec-math-english.webp' | relative_url }}" alt="Chuyên mục Tiếng Anh qua các bài toán">
</figure>

## Bài số 89

**PROBLEM.** *Show that $(2^n)!$ is divisible by $2^{2n - 1}$ for any positive integer $n$.*

**Solution.** We have $2^{2n - 1} = 2^n \times 2^{n - 1}$ and $(2^n)! = 1 \times 2 \times \dots \times (2^n - 1) \times 2^n$. Therefore, it is enough to show that $1 \times 2 \times \dots \times (2^n - 1)$ is divisible by $2^{n - 1}$ $(1)$.

But for any positive integer $n$, we have $2^{n - 1} \le 2^n - 1$. In other words, $2^{n - 1}$ must appear somewhere in the product of consecutive numbers $1 \times 2 \times \dots \times (2^n - 1)$. Thus $(1)$ is verified.

### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| *divisible by* | chia hết cho |
| *enough to show that* | chỉ cần chỉ ra / chứng minh |
| *in other words* | nói cách khác |
| *consecutive* | liên tiếp |
| *is verified* | được xác nhận |

*Translated by Nguyễn Phú Hoàng Lan (College of Science – Vietnam National University, Hanoi)*

## Bài dịch số 87

**BÀI TOÁN.** *Cho một đa giác với các đỉnh có tọa độ nguyên (các điểm trên lưới có tọa độ nguyên). Chứng minh rằng diện tích của đa giác đó là một số hữu tỉ.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/figures/fig-09-1.svg' | relative_url }}" alt="Hình 1 — Đa giác nguyên">
  <figcaption>Hình 1: Chia một đa giác nguyên thành các tam giác.</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/figures/fig-09-2.svg' | relative_url }}" alt="Hình 2 — Tam giác ABC mở rộng thành hình chữ nhật CEDF">
  <figcaption>Hình 2: Mở rộng tam giác $ABC$ thành hình chữ nhật $CEDF$ có các cạnh song song trục tọa độ.</figcaption>
</figure>

Ta chỉ cần chứng minh mệnh đề đúng với một tam giác vì chúng ta luôn có thể chia một đa giác bất kì thành nhiều tam giác.

Đối với tam giác $ABC$ chúng ta có thể mở rộng thành hình chữ nhật $CEDF$ như trong Hình 2. Rõ ràng các đỉnh $C, E, D, F$ đều có tọa độ nguyên. Từ đó diện tích của hình chữ nhật $CEDF$ và diện tích các tam giác $ABD, AFC, BEC$ là các số hữu tỉ. Do đó diện tích tam giác $ABC$ cũng là một số hữu tỉ.

*Lưu ý:* Chúng ta có một công thức đẹp về diện tích của các đa giác mà các đỉnh có tọa độ nguyên. Đó là **định lí Pick**: Cho đa giác đơn (không tự cắt) $P$. Khi đó:

$$A_P = I_P + \frac{1}{2}B_P - 1$$

với $A_P, I_P, B_P$ lần lượt là diện tích đa giác $P$, số các điểm có tọa độ nguyên nằm trong $P$, số các điểm có tọa độ nguyên nằm trên các cạnh của $P$.

*Nhận xét.* Các bạn Trần Thị Thanh Thư (12 Toán 1, THPT chuyên Quốc học Huế, Thừa Thiên Huế) và Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) có bài dịch tốt, gửi bài về Tòa soạn sớm. Xin hoan nghênh các bạn.

*— Hồ Hải (Hà Nội)*
