---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 567 – Sai ở đâu nhỉ?)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihiv – Trần Minh Vũ"
issue: 571
month: 1
year: 2025
magazine_pages: "47, 43"
pages: "47, 43"
lang: vi
permalink: /thtt/571/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: SAI Ở ĐÂU NHỈ? *(Đề đăng trên TH&TT số 567, tháng 9/2024)*

**Phân tích sai lầm.** Lời giải của học sinh mắc hai lỗi sai:
1. Chỉ xét trường hợp $IJ = HJ + IH = 5\sqrt{3} + \sqrt{3} = 6\sqrt{3}$, bỏ sót trường hợp $IJ = HJ - IH = 5\sqrt{3} - \sqrt{3} = 4\sqrt{3}$.
2. Trong trường hợp đã xét lại không loại điểm $J(-6; -8; -5)$: với $J(-6; -8; -5)$ thì $JH = 7\sqrt{3} \Rightarrow JA = \sqrt{JH^2 + r^2} = \sqrt{147 + 6} = 3\sqrt{17} > 9$.

**Lời giải đúng.** Bổ sung trường hợp $IJ = 4\sqrt{3}$ thu được điểm $J(-4; -6; -3)$. Hoặc có thể giải trực tiếp không cần chia trường hợp:

Mặt cầu $(S)$ tâm $I(0; -2; 1)$, bán kính $R = 3$. Gọi $H$ là tâm đường tròn $(C)$. Mặt phẳng $(P)$ có VTPT $\vec{n}(1; 1; 1)$, đường thẳng $IH$ có phương trình $\dfrac{x}{1} = \dfrac{y + 2}{1} = \dfrac{z - 1}{1}$.

Giao điểm $H = (P) \cap (IH) \Rightarrow H(t; -2 + t; 1 + t) \in (P) \iff 3t - 3 = 0 \iff t = 1 \Rightarrow H(1; -1; 2)$.

Ta có $d = d(I, (P)) = \dfrac{|-2 + 1 - 2|}{\sqrt{3} } = \sqrt{3}$, bán kính đường tròn $(C)$ là $r = \sqrt{R^2 - d^2} = \sqrt{6}$.

Với mặt cầu mới bán kính $R' = 9$ thì $JH = \sqrt{R'^2 - r^2} = \sqrt{75}$. Do $J \in (IH)$ nên $J(m; -2 + m; 1 + m) \Rightarrow \overrightarrow{JH}(m - 1; m - 1; m - 1)$. Từ $JH^2 = 75 \iff 3(m - 1)^2 = 75 \iff m - 1 = \pm 5 \Rightarrow m \in \{6; -4\}$, cho hai tâm $J_1(6; 4; 7)$ và $J_2(-4; -6; -3)$.

Phương trình hai mặt cầu cần tìm:
$$(x - 6)^2 + (y - 4)^2 + (z - 7)^2 = 81;\qquad (x + 4)^2 + (y + 6)^2 + (z + 3)^2 = 81.$$

*Nhận xét:* Hoan nghênh bạn Nguyễn Hùng Cường (An Nhơn, Bình Định) đã phát hiện sai lầm và giải đúng. — **Kihiv**

## SAI Ở ĐÂU NHỈ? *(Kỳ 571)*

Trong giờ ôn tập thi học sinh giỏi cấp tỉnh lớp 12 có bài tập sau:

**BÀI TOÁN.** *Giải phương trình lượng giác $\cos^{2024} x + \sin^{2025} x = 1$.*

**Bạn Hùng giải như sau:**
Phương trình tương đương với
$$(1 - \sin^2 x)^{1012} + (\sin^2 x)^{\frac{2025}{2} } = 1.$$
Đặt $t = \sin^2 x \in [0; 1]$ và xét $f(t) = (1 - t)^{1012} + t^{\frac{2025}{2} }$ trên $[0; 1]$. Ta có:
$$f'(t) = -1012(1 - t)^{1011} + \frac{2025}{2} t^{\frac{2023}{2} },$$
$$f''(t) = 1012 \cdot 1011 (1 - t)^{1010} + \frac{2025 \cdot 2023}{4} t^{\frac{2021}{2} } > 0,\ \forall t.$$
Suy ra $f'(t)$ có tối đa một nghiệm. Hơn nữa $f'(0) = -1012,\ f'(1) = \dfrac{2025}{2} \Rightarrow f'(0)f'(1) < 0$, nên tồn tại duy nhất $a \in (0; 1)$ để $f'(a) = 0$.

Bảng biến thiên trên $[0; 1]$ cho thấy $f(t)$ giảm từ $f(0) = 1$ xuống $f(a)$ rồi tăng lên $f(1) = 1$. Do đó phương trình $f(t) = 1$ có nghiệm:
$$\left[\begin{array}{l} t = 0 \\ t = 1 \end{array}\right. \iff \left[\begin{array}{l} \sin^2 x = 0 \\ \cos^2 x = 0 \end{array}\right. \iff \sin 2x = 0 \iff x = \frac{k\pi}{2},\ k \in \mathbb{Z}.$$
Vậy tập nghiệm là $S = \left\{\dfrac{k\pi}{2},\ k \in \mathbb{Z}\right\}$.

*Cả lớp đều cho rằng lời giải của Hùng là hoàn hảo. Theo em, em có tìm ra điểm sai nào không?*

— *Trần Minh Vũ (GV THPT chuyên Hùng Vương, Gia Lai)*
