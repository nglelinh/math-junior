---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 35 & Bài dịch số 32"
slug: 11-tieng-anh-qua-cac-bai-toan-bai-so-35
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan (dịch) & Hồ Hải (Hà Nội)"
issue: 494
month: "08"
year: 2018
magazine_pages: "43"
pages: [47]
lang: vi
permalink: /thtt/494/11-tieng-anh-qua-cac-bai-toan-bai-so-35/
---

## BÀI SỐ 35

**Problem.** *Given that $\cos a = x$, where $a$ is an acute angle. Find $\tan a$ in terms of $x$.*

**Solution 1.** We have $\tan a = \dfrac{\sin a}{\cos a}$. But $\sin^2 a + \cos^2 a = 1$, $\sin^2 a = 1 - x^2$. But since $a$ is an acute angle, $\sin a > 0$, and hence $\sin a = \sqrt{1 - x^2}$. Thus $\tan a = \dfrac{\sqrt{1 - x^2}}{x}$.

**Solution 2** *(Solving triangle)*. We draw a right triangle with an acute angle $a$, the length of the adjacent side is equal to $x$ and the hypotenuse $1$. By Pythagoras' theorem, the opposite is equal to $\sqrt{1 - x^2}$. Hence

$$\tan a = \frac{\text{opp}}{\text{adj}} = \frac{\sqrt{1 - x^2}}{x}.$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/figures/hinh-14-tieng-anh-tam-giac.svg' | relative_url }}" alt="Tam giác vuông có cạnh huyền 1, cạnh kề x và cạnh đối căn(1 - x^2)">
<figcaption>Minh họa kỹ thuật giải tam giác (Solving triangle).</figcaption>
</figure>

**Remarks.**

- The above techniques are very useful when computing some trigonometric integrations.
- The second technique is usually very clear and can be applied with the angles in the general case too. And in that we maybe need to notice more carefully about the sign.

### TỪ VỰNG

| Tiếng Anh | Nghĩa tiếng Việt |
| :--- | :--- |
| *Acute angle* | góc nhọn |
| *Solving triangle* | kỹ thuật giải tam giác (tìm $\sin, \cos, \tan, \ldots$ khi biết một trong các giá trị đó) |
| *Adjacent side* | cạnh kề |
| *Hypotenuse* | cạnh huyền |
| *Trigonometric* | lượng giác (tính từ) |
| *Integration* | tích phân |
| *Adjust* | điều chỉnh |
| *Sign* | dấu |

*Translated by NGUYEN PHU HOANG LAN (College of Science – Vietnam National University, Hanoi)*

## BÀI DỊCH SỐ 32

**Bài toán.** *Cho khối nón đứng, đáy là hình tròn với chiều cao bằng $2$ và bán kính đáy bằng $1$. Một khối trụ đứng, đáy là hình tròn nội tiếp trong hình nón đó. Hỏi khi nào thì hình trụ có thể tích lớn nhất?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/figures/hinh-15-tieng-anh-non-tru.svg' | relative_url }}" alt="Khối trụ nội tiếp trong khối nón đứng chiều cao 2 bán kính đáy 1 và mặt cắt tam giác vuông ABC">
<figcaption>Hình vẽ Bài dịch số 32.</figcaption>
</figure>

**Lời giải.** Gọi độ dài đường cao của hình trụ là $h$. Khi đó bán kính đáy của hình trụ sẽ là $r = 1 - \dfrac{h}{2}$ (sử dụng định lý Thales, xem hình vẽ). Từ đó thể tích của khối trụ sẽ là $V(h) = h \cdot S_{\text{đáy}} = h \cdot \pi \cdot \left(1 - \dfrac{h}{2}\right)^2$. Vì $h + \left(1 - \dfrac{h}{2}\right) + \left(1 - \dfrac{h}{2}\right) = 2 = \text{hằng số}$, ta thấy $V(h)$ đạt giá trị lớn nhất khi $h = 1 - \dfrac{h}{2}$ hay $h = \dfrac{2}{3}$ (sử dụng BĐT Cauchy). $\blacksquare$

**Lưu ý.** Ta có thể sử dụng công cụ đạo hàm để tìm điểm cực đại (địa phương) của đồ thị hàm số $V(h) = h \cdot \pi \cdot \left(1 - \dfrac{h}{2}\right)^2$.

**Nhận xét.** *(Các bạn đọc từ Hà Nội, Hưng Yên, Thừa Thiên Huế, Bến Tre có bài dịch tốt, gửi về Tòa soạn sớm hơn cả.)*

*HỒ HẢI (Hà Nội)*
