---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 563 – Sai ở đâu nhỉ?)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Thanh Giang"
issue: 567
month: 9
year: 2024
magazine_pages: "47, 43"
pages: "47, 43"
lang: vi
permalink: /thtt/567/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: BÀI TOÁN SỐ PHỨC

*(Đề đăng trên TH&TT số 563, tháng 5 năm 2024)*

**Phân tích sai lầm.** Lỗi sai của bạn Hoa là việc đánh giá $|z|$ chỉ cho chúng ta phạm vi nhỏ nhất và lớn nhất của $|z|$, chứ không thể chỉ rõ tập hợp của $z$. Do đó khẳng định luôn tập hợp của $z$ là sai. Dưới đây là lời giải đúng.

**Lời giải đúng.** Biến đổi giả thiết:
$$|z^2 - 3 - 4i| = 2|z| \Leftrightarrow |z^2 - (3 + 4i)| = 2|z| \Leftrightarrow |z^2 - (2 + i)^2| = 2|z| \Leftrightarrow |z - 2 - i|\cdot|z + 2 + i| = 2|z|.$$
Gọi $A(2, 1)$, $B(-2, -1)$, $O(0, 0)$ (chú ý $O$ là trung điểm $AB$). Khi đó giả thiết trở thành $zA \cdot zB = 2|z|$, với ký hiệu $zA, zB$ là khoảng cách từ điểm biểu diễn $z$ đến $A, B$. Ta có:
$$\begin{aligned}
zA \cdot zB = 2|z| &\Leftrightarrow zA^2 \cdot zB^2 = 4|z|^2 \\
&\Leftrightarrow \overrightarrow{zA}^2 \cdot \overrightarrow{zB}^2 = 4|z|^2 \Leftrightarrow \bigl[(\overrightarrow{zO} + \overrightarrow{OA})\cdot(\overrightarrow{zO} + \overrightarrow{OB})\bigr]^2 = 4|z|^2 \\
&\Leftrightarrow \bigl[(\overrightarrow{zO} + \overrightarrow{OA})\cdot(\overrightarrow{zO} - \overrightarrow{OA})\bigr]^2 = 4|z|^2 \\
&\Leftrightarrow \bigl(\overrightarrow{zO}^2 - \overrightarrow{OA}^2\bigr)^2 = 4|z|^2 \\
&\Leftrightarrow (|z|^2 - 5)^2 = 4|z|^2 \Leftrightarrow |z|^4 - 14|z|^2 + 25 = 0 \\
&\Leftrightarrow \left[\begin{aligned} |z|^2 &= 7 + 2\sqrt{6} \\ |z|^2 &= 7 - 2\sqrt{6} \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} |z| &= \sqrt{6} + 1 \\ |z| &= \sqrt{6} - 1. \end{aligned}\right.
\end{aligned}$$
Như vậy, tập hợp các số phức $z$ thỏa mãn yêu cầu bài toán là $2$ đường tròn: $(C_1)$ tâm $O(0, 0)$, bán kính $R_1 = \sqrt{6} + 1$ và $(C_2)$ tâm $O(0, 0)$, bán kính $R_2 = \sqrt{6} - 1$.

*Nhận xét.* Rất tiếc là không có bạn nào phát hiện được sai lầm trong lời giải bài này.

*KIHIVI*

---

## SAI Ở ĐÂU NHỈ?

**Bài toán.** *Trong không gian với hệ trục tọa độ $Oxyz$ cho mặt phẳng $(P): x + y + z - 2 = 0$ và mặt cầu $(S): x^2 + (y+2)^2 + (z-1)^2 = 9$ cắt nhau theo đường tròn $(C)$. Viết phương trình mặt cầu $(S')$ có bán kính bằng $9$ và đi qua đường tròn $(C)$.*

**Một học sinh giải như sau:**

Mặt cầu $(S)$ có tâm $I(0; -2; 1)$, bán kính $R = 3$. Gọi $H$ là tâm đường tròn $(C)$. Mặt phẳng $(P)$ có vectơ pháp tuyến $\vec{n}(1; 1; 1)$. Đường thẳng $IH$ đi qua $I(0; -2; 1)$ nhận $\vec{n}(1; 1; 1)$ làm vectơ chỉ phương có phương trình:
$$\frac{x}{1} = \frac{y+2}{1} = \frac{z-1}{1}.$$
Do $(P) \cap (IH) = \{H\} \Rightarrow H(t; -2+t; 1+t) \in (P) \Leftrightarrow t + t - 2 + t + 1 - 2 = 0 \Leftrightarrow t = 1 \Rightarrow H(1; -1; 2)$.
Ta có:
$$d = d\bigl(I; (P)\bigr) = \frac{|-2 + 1 - 2|}{\sqrt{1^2 + 1^2 + 1^2}} = \sqrt{3}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-11-1.svg' | relative_url }}" alt="Hình minh họa mặt cầu (S) tâm I, đường tròn giao tuyến (C) tâm H và tâm J của mặt cầu (S')">
  <figcaption>Hình minh họa lời giải bài toán mặt cầu</figcaption>
</figure>

Khi đó bán kính đường tròn $(C)$ là:
$$r = \sqrt{R^2 - d^2} = \sqrt{3^2 - 3} = \sqrt{6}.$$
Gọi $J$ là tâm mặt cầu cần tìm, khi đó:
$$JH = \sqrt{JA^2 - r^2} = \sqrt{9^2 - 6} = 5\sqrt{3}.$$
Ta có: $IJ = HJ + IH = 5\sqrt{3} + \sqrt{3} = 6\sqrt{3}$.
$J \in (IH) \Rightarrow J(m; -2+m; 1+m) \Rightarrow \overrightarrow{IJ} = (m; m; m)$.
Do đó:
$$IJ^2 = (6\sqrt{3})^2 \Leftrightarrow 3m^2 = 108 \Leftrightarrow m = \pm 6 \Rightarrow J_1(6; 4; 7);\; J_2(-6; -8; -5).$$
Phương trình các mặt cầu cần tìm là:
$$(x-6)^2 + (y-4)^2 + (z-7)^2 = 81; \qquad (x+6)^2 + (y+8)^2 + (z+5)^2 = 81.$$

**Theo bạn lời giải trên sai ở đâu nhỉ?**

*NGUYỄN THANH GIANG (GV trường THPT chuyên Hưng Yên)*
