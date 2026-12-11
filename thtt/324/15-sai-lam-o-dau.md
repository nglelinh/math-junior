---
layout: thtt_article
title: "Sai lầm ở đâu?: Giải đáp «Cách giải hay?» — Giải phương trình lượng giác không khó!"
slug: "15-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Nguyễn Đức Điệp"
issue: 324
month: "06"
year: 2004
magazine_pages: "27"
pages: "27"
lang: vi
permalink: /thtt/324/15-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp bài: Cách giải hay?

*(THTT số 322, tháng 4 năm 2004)*

Trước hết ta nhớ lại một kết quả đúng sau: Trong mặt phẳng cho hai điểm $A, B$ và đường thẳng $(d)$ đi qua $C$. Khi đó:

a) Nếu $A, B$ cùng phía so với $(d)$ thì $CA + CB$ đạt giá trị nhỏ nhất (GTNN) khi $C$ là giao điểm của $AB_1$ với đường thẳng $(d)$ (trong đó $B_1$ là điểm đối xứng với $B$ qua $d$), lúc đó $CA + CB = AB_1$.

b) Nếu $A, B$ khác phía nhau so với $(d)$ thì $CA + CB$ đạt GTNN khi $C$ là giao điểm của $AB$ với $(d)$, lúc đó $CA + CB = AB$.

- **Phân tích sai lầm:** Trong lời giải đề xuất, đã chọn $A\left(\dfrac{1}{2}, \dfrac{\sqrt{3}}{2}\right)$; $B\left(\dfrac{\sqrt{3}}{2}, \dfrac{1}{2}\right)$ là hai điểm cùng phía so với trục hoành. Đoạn $AB$ không cắt trục $Ox$, từ đó đẳng thức ở BĐT $CA + CB \ge AB$ không xảy ra (không tồn tại điểm $C_0 \in Ox$ sao cho $C_0 A + C_0 B = AB$), nghĩa là $CA + CB > AB$. Vậy việc kết luận GTNN của hàm $f(x)$ bằng $\dfrac{\sqrt{2}(\sqrt{3} - 1)}{2}$ là sai lầm.
- **Khắc phục sai lầm:** Xét hệ trục tọa độ $Oxy$, trên đó chọn $A\left(\dfrac{1}{2}, \dfrac{\sqrt{3}}{2}\right)$, $B_1\left(\dfrac{\sqrt{3}}{2}, -\dfrac{1}{2}\right)$ và $C(x, 0)$. Ta có $f(x) = CA + CB_1 \ge AB_1$ (trong đó $AB_1 = \sqrt{\left(\dfrac{\sqrt{3}}{2} - \dfrac{1}{2}\right)^2 + \left(-\dfrac{1}{2} - \dfrac{\sqrt{3}}{2}\right)^2} = \sqrt{2}$) nên $f(x) \ge \sqrt{2}$ ($\forall x \in \mathbb{R}$). Đẳng thức xảy ra khi $x = \sqrt{3} - 1$. Do đó GTNN của hàm số đã cho là $\sqrt{2}$ đạt được khi $x = \sqrt{3} - 1$.

*Nhận xét.* Những bạn có đáp án tốt hơn cả: Hoàng Văn Tuyến (Bắc Ninh), Cao Xuân Nam (Hà Giang), Vũ Hồng Toản (ĐHKHTN, ĐHQG Hà Nội), Đỗ Văn Bảo (ĐHKHTN – ĐHQG Hà Nội — Tòa soạn hoan nghênh bạn Bảo đã đưa ra một số phương án để giải bài toán tổng quát: *"Tìm GTNN của hàm số $f(x) = \sqrt{x^2 + ax + b} + \sqrt{x^2 + cx + d}$ với điều kiện $a^2 - 4b < 0$ và $c^2 - 4d < 0$"*), Lê Văn Lương (Nghệ An).

*Ngọc Hiển*

## Giải phương trình lượng giác không khó!

Trong giờ luyện tập giải PT lượng giác:

$$\sin x + \cos x = \tan x(1 + \sin x) - 1 \qquad (1)$$

Một học sinh trong lớp đề xuất một lời giải chỉ sau 5 phút:

- ĐK: $\cos x \ne 0 \Leftrightarrow x \ne \dfrac{\pi}{2} + k\pi$ ($k \in \mathbb{Z}$).
- Đặt $t = \tan\dfrac{x}{2} \Rightarrow \sin x = \dfrac{2t}{1 + t^2}$, $\cos x = \dfrac{1 - t^2}{1 + t^2}$, $\tan x = \dfrac{2t}{1 - t^2}$. PT $(1)$ trở thành:

$$\frac{2t}{1 + t^2} + \frac{1 - t^2}{1 + t^2} = \frac{2t}{1 - t^2}\left(1 + \frac{2t}{1 + t^2}\right) - 1 \quad (\text{ĐK } t \ne \pm 1)$$

$$\Leftrightarrow (2t + 1 - t^2)(1 - t^2) = 2t(1 + t^2 + 2t) - (1 - t^4)$$

$$\Leftrightarrow 2t^3 + 3t^2 - 1 = 0 \Leftrightarrow (t + 1)^2(2t - 1) = 0$$

$$\Rightarrow t = \frac{1}{2} \quad (\text{nghiệm } t = -1 \text{ loại}), \text{ khi đó } \tan\frac{x}{2} = \frac{1}{2} = \tan\alpha \; \left(\text{đặt } \tan\alpha = \frac{1}{2}\right)$$

$$\Rightarrow x = 2\alpha + 2m\pi \quad (m \in \mathbb{Z}).$$

Bạn nhận xét như thế nào về lời giải của học sinh đó? Bạn giải như thế nào?

*Nguyễn Đức Điệp (GV THPT Kinh Môn, Hải Dương)*
