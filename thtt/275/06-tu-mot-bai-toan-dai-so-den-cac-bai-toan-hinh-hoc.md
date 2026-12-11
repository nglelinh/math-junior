---
layout: thtt_article
title: "Từ một bài toán đại số đến các bài toán hình học"
slug: "06-tu-mot-bai-toan-dai-so-den-cac-bai-toan-hinh-hoc"
section: "Dành cho các bạn thi vào đại học"
author: "Lưu Xuân Tình (GV trường THPT Lam Sơn, Thanh Hóa)"
issue: 275
month: "05"
year: 2000
magazine_pages: "5–6"
pages: "5–6"
lang: vi
permalink: /thtt/275/06-tu-mot-bai-toan-dai-so-den-cac-bai-toan-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/photos/luu-xuan-tinh.webp' | relative_url }}" alt="Chân dung Thạc sĩ Lưu Xuân Tình">
  <figcaption>Thạc sĩ Lưu Xuân Tình — Giáo viên trường THPT Lam Sơn, Thanh Hóa</figcaption>
</figure>

> *Thạc sĩ Lưu Xuân Tình, sinh ngày 29.01.1956 tại Nghi Sơn, Tĩnh Gia, Thanh Hóa. Đã giảng dạy tại Khối Chuyên Toán và Khoa Toán, ĐHSP Vinh từ năm 1977 đến năm 1988. Hiện nay là giáo viên trường THPT Lam Sơn, Thanh Hóa. Đã đào tạo học sinh đạt gần 40 giải Toán quốc gia, 1 Huy chương Đồng Olympic Toán châu Á - Thái Bình Dương, 1 Huy chương Vàng và 1 Huy chương Bạc Olympic Toán quốc tế.*

Trong quá trình dạy và học toán, chúng ta đã giải nhiều bài tập, chứng minh nhiều đẳng thức, bất đẳng thức... nhưng thông thường chỉ dừng lại ở các bài tập rời rạc đó, ít khi trăn trở suy ngẫm tìm mối liên hệ giữa chúng với nhau, *«tìm ra cái có ích khi giải các bài toán khác»* (Pôlya). Đặc biệt là mối quan hệ giữa các bài toán đại số với các bài toán hình học. Ở bài viết này, xin giới thiệu một cách tập dượt sáng tạo, bắt đầu từ một kết quả trong bài toán đại số rồi liên hệ với các kết quả quen thuộc trong tam giác, từ đó có thể khai thác và sáng tạo ra nhiều bài toán mới đầy thú vị.

**Bài toán đại số.** *Đối với bất kì $x \in \left(0, \frac{\pi}{2}\right)$ ta luôn có:*
$$\frac{x}{2} < \operatorname{tg}\frac{x}{2} < \frac{2x}{\pi} < \sin x < x.$$

*Chứng minh.* Dưới đây chỉ chứng minh hai bất đẳng thức:
$$\sin x > \frac{2x}{\pi} \quad \text{và} \quad \operatorname{tg}\frac{x}{2} < \frac{2x}{\pi}.$$

a) Đặt $f(x) = \frac{1}{x}\sin x$ là hàm số xác định và liên tục trong $\left(0, \frac{\pi}{2}\right]$. Ta có:
$$f'(x) = \frac{x\cos x - \sin x}{x^2}.$$
Đặt $g(x) = x\cos x - \sin x$ trong $\left[0; \frac{\pi}{2}\right]$, khi đó $g'(x) = -x\sin x \le 0 \implies g(x)$ nghịch biến trong đoạn $\left[0, \frac{\pi}{2}\right]$ nên $g(x) < g(0) = 0$ với $x \in \left(0, \frac{\pi}{2}\right]$.
Do đó $f'(x) < 0$ với mọi $x \in \left(0, \frac{\pi}{2}\right]$ suy ra $f(x) > f\left(\frac{\pi}{2}\right) = \frac{2}{\pi}$ hay $\sin x > \frac{2x}{\pi}$ với $x \in \left(0, \frac{\pi}{2}\right)$.

b) Đặt $h(x) = \frac{1}{x}\operatorname{tg}\frac{x}{2}$ xác định và liên tục trên $\left(0, \frac{\pi}{2}\right]$. Ta có:
$$h'(x) = \frac{x - \sin x}{2x^2\cos^2\frac{x}{2}} > 0 \quad \forall x \in \left(0, \frac{\pi}{2}\right)$$
nên hàm số $h(x)$ đồng biến, do đó $h(x) < h\left(\frac{\pi}{2}\right) = \frac{2}{\pi}$ hay $\operatorname{tg}\frac{x}{2} < \frac{2x}{\pi}$ với $x \in \left(0, \frac{\pi}{2}\right)$ (đpcm).

Xét $\triangle ABC$ với các kí hiệu quen biết: $BC = a, CA = b, AB = c$. Gọi $A, B, C$ là độ lớn các góc trong tam giác tính bằng radian; $r, R, p, S$ thứ tự là bán kính đường tròn nội tiếp, bán kính đường tròn ngoại tiếp, nửa chu vi và diện tích tam giác; $l_a, h_a, m_a, r_a$ tương ứng là độ dài đường phân giác, đường cao, đường trung tuyến và bán kính đường tròn bàng tiếp ứng với đỉnh $A$...

**Bài toán 1.** *Trong tam giác $ABC$ nhọn ta luôn có:*
$$\frac{p\pi}{4R} < A\cos^2\frac{A}{2} + B\cos^2\frac{B}{2} + C\cos^2\frac{C}{2} < \frac{p}{R}.$$

Từ định lí hàm số sin quen thuộc trong tam giác ta có:
$$\sin A + \sin B + \sin C = \frac{p}{R}$$
$$A\cos^2\frac{A}{2} < 2\operatorname{tg}\frac{A}{2}\cos^2\frac{A}{2} = \sin A < \frac{4}{\pi}A\cos^2\frac{A}{2}.$$

**Bài toán 2.** *Trong tam giác $ABC$ nhọn, ta luôn có:*
$$\sqrt{2}p < \sqrt{r_a\sin A} + \sqrt{r_b\sin B} + \sqrt{r_c\sin C} < \frac{\pi}{2}\sqrt{2}p.$$

Bài toán này được xây dựng từ công thức $r_a = p\operatorname{tg}\frac{A}{2}$, $r_b = p\operatorname{tg}\frac{B}{2}$, $r_c = p\operatorname{tg}\frac{C}{2}$, kết hợp với kết quả $\frac{A}{\pi} < \sin\frac{A}{2} < \frac{A}{2}$ ta được
$$\frac{A\sqrt{2p}}{\pi} < \sqrt{r_a\sin A} = \sqrt{2p}\sin\frac{A}{2} < \sqrt{2p}\cdot\frac{A}{2}.$$
Do đó
$$\frac{\sqrt{2p}}{\pi}(A + B + C) < \sqrt{r_a\sin A} + \sqrt{r_b\sin B} + \sqrt{r_c\sin C} < \sqrt{2p}\,\frac{A + B + C}{2}.$$

**Bài toán 3.** *Trong tam giác $ABC$ nhọn, ta luôn có:*
$$4 < h_a\left(\frac{1}{b} + \frac{1}{c}\right) + h_b\left(\frac{1}{c} + \frac{1}{a}\right) + h_c\left(\frac{1}{a} + \frac{1}{b}\right) < 2\pi.$$

Bài toán được xuất phát từ kết quả:
$$\sin B = \frac{h_a}{c} = \frac{h_c}{a}, \quad \sin A = \frac{h_b}{c} = \frac{h_c}{b}, \quad \sin C = \frac{h_a}{b} = \frac{h_b}{a}$$
và từ kết quả của bài toán đại số ta có: $2 < \sin A + \sin B + \sin C < \pi$. Do đó ta được đpcm.

**Bài toán 4.** *Trong $\triangle ABC$ nhọn ta luôn có:*
$$\frac{12R}{\pi} < \frac{ab}{l_c} + \frac{bc}{l_a} + \frac{ca}{l_b} < 3\pi R.$$

Bài toán được xây dựng từ công thức $l_a = \frac{2bc\cos\frac{A}{2}}{b + c}$ và kết hợp với kết quả bài toán trên:
$$\frac{R(B + C)}{\pi - A}\pi > \frac{bc}{l_a} = \frac{b + c}{2\cos\frac{A}{2}} = \frac{2R(\sin B + \sin C)}{2\sin\left(\frac{\pi}{2} - \frac{A}{2}\right)} > \frac{R\cdot\frac{2(C + B)}{\pi}}{\frac{\pi}{2} - \frac{A}{2}}$$
$$\implies \frac{\pi R(B + C)}{B + C} > \frac{bc}{l_a} > \frac{4R}{\pi}\cdot\frac{B + C}{B + C} \implies \pi R > \frac{bc}{l_a} > \frac{4R}{\pi}.$$
Hoàn toàn tương tự ta cũng có $\pi R > \frac{ab}{l_c} > \frac{4R}{\pi}$, $\pi R > \frac{ca}{l_b} > \frac{4R}{\pi}$ và suy ra đpcm.

**Bài toán 5.** *Trong tam giác $ABC$ nhọn, ta có:*
$$\pi(2R - r) < aA + bB + cC < 4(2R - r).$$

Từ các kết quả:
$$r_a = p\operatorname{tg}\frac{A}{2}, \quad r_b = p\operatorname{tg}\frac{B}{2}, \quad r_c = p\operatorname{tg}\frac{C}{2}$$
$$r = (p - a)\operatorname{tg}\frac{A}{2} = (p - b)\operatorname{tg}\frac{B}{2} = (p - c)\operatorname{tg}\frac{C}{2}$$
dẫn đến $r_a = r + a\operatorname{tg}\frac{A}{2}$, $r_b = r + b\operatorname{tg}\frac{B}{2}$, $r_c = r + c\operatorname{tg}\frac{C}{2}$.
Suy ra: $r_a + r_b + r_c = 4R + r$.
Áp dụng kết quả bài toán đại số ta được:
$$4R + r = 3r + a\operatorname{tg}\frac{A}{2} + b\operatorname{tg}\frac{B}{2} + c\operatorname{tg}\frac{C}{2} < 3r + \frac{2}{\pi}(aA + bB + cC)$$
và
$$4R + r = 3r + a\operatorname{tg}\frac{A}{2} + b\operatorname{tg}\frac{B}{2} + c\operatorname{tg}\frac{C}{2} > 3r + \frac{1}{2}(aA + bB + cC).$$
Từ đó sẽ có đpcm.

Để kết thúc, mời các bạn phân tích để thấy các bài toán sau đây được hình thành từ các công thức quen thuộc nào trong tam giác:

**Bài toán.** *Trong tam giác nhọn ta luôn có:*
- a) $2\pi p - 8(R + r) < aA + bB + cC < 2\pi p - 2\pi(R + r)$
- b) $\dfrac{\pi S}{2} < (p - a)(p - b) + (p - b)(p - c) + (p - c)(p - a) < 2S$
- c) $abc < a^2(p - a) + b^2(p - b) + c^2(p - c) < \dfrac{\pi}{2}abc$
- d) $\dfrac{4}{\pi^2}(A^2 + B^2 + C^2) < \dfrac{m_a^2 + m_b^2 + m_c^2}{3R^2} < A^2 + B^2 + C^2$
- e) $4 < l_a\left(\dfrac{1}{b} + \dfrac{1}{c}\right) + l_b\left(\dfrac{1}{c} + \dfrac{1}{a}\right) + l_c\left(\dfrac{1}{b} + \dfrac{1}{a}\right) < 2\pi$.

Cuối cùng với cách làm trên các bạn sẽ viết tiếp được nhiều bài toán mới thú vị hơn (riêng tác giả đã tìm được không ít hơn 50 bài).
