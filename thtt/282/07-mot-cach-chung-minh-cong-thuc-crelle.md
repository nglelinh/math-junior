---
layout: thtt_article
title: "Một cách chứng minh công thức Crelle"
slug: "07-mot-cach-chung-minh-cong-thuc-crelle"
section: "Bạn đọc tìm tòi"
author: "Bùi Viết Lộc (12A, PTCT ĐHKHTN – ĐHQG Hà Nội)"
issue: 282
month: "12"
year: 2000
magazine_pages: "9, 6"
pages: "9, 6"
lang: vi
permalink: /thtt/282/07-mot-cach-chung-minh-cong-thuc-crelle/
---

Trong hình học không gian có một bài toán do nhà toán học Cơrenlơ[^1] nêu ra.

**Bài toán 1.** Cho tứ diện $ABCD$ có thể tích $V$ và bán kính mặt cầu ngoại tiếp $R$.
- a) Chứng minh rằng các số $AB \cdot CD$, $AC \cdot DB$, $AD \cdot BC$ là số đo độ dài ba cạnh của một tam giác.
- b) Gọi $S$ là diện tích tam giác nói trong câu a, chứng minh rằng:
$$S = 6VR.$$

Hệ thức các số đo $S = 6VR$ được gọi là *công thức Crelle*. Cách chứng minh thông thường của công thức Crelle có thể tìm thấy trong nhiều tài liệu (chẳng hạn báo THTT số 191 tháng 5 năm 1993 với bài *"Ẩn sau định lí Ptôlêmê"* của tác giả Lê Quốc Hán). Tuy nhiên, chứng minh ở đó quá dài và phức tạp. Bài viết này sẽ giới thiệu một cách chứng minh khác, vẽ hình phụ đơn giản hơn cho bài toán 1 và công thức Crelle.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/282/figures/fig-crelle.svg' | relative_url }}" alt="Hình vẽ chứng minh công thức Crelle">
</figure>

**a)** Gọi $O$ là tâm mặt cầu ngoại tiếp tứ diện $ABCD$, $A'$ là điểm xuyên tâm đối của $A$, $H$ là trung điểm của $AO$. Gọi $(\alpha)$ là mặt phẳng qua $H$ và vuông góc với $AO$. Gọi $B', C', D'$ lần lượt là giao điểm của $(\alpha)$ với $AB, AC, AD$. Dễ thấy các tam giác vuông $AHB'$, $ABA'$ đồng dạng. Suy ra:
$$\frac{AB'}{AH} = \frac{AA'}{AB} \implies AB \cdot AB' = AH \cdot AA' = \frac{1}{2} R \cdot 2R = R^2.$$
Tương tự như vậy ta có:
$$AB \cdot AB' = AC \cdot AC' = AD \cdot AD' = R^2 \qquad (1)$$
Từ đó suy ra các tam giác $ABC$ và $AC'B'$ đồng dạng.
$$\implies B'C' = \frac{BC \cdot AC'}{AB} = \frac{BC \cdot AC' \cdot AC \cdot AD}{AB \cdot AC \cdot AD} = \frac{AD \cdot BC \cdot R^2}{AB \cdot AC \cdot AD} \quad \text{(theo (1))}$$
$$\implies \frac{B'C'}{AD \cdot BC} = \frac{R^2}{AB \cdot AC \cdot AD}.$$
Tương tự như vậy, ta có:
$$\frac{B'C'}{AD \cdot BC} = \frac{C'D'}{AB \cdot CD} = \frac{D'B'}{AC \cdot DB} = \frac{R^2}{AB \cdot AC \cdot AD}.$$
Suy ra $AB \cdot CD$, $AC \cdot DB$, $AD \cdot BC$ là độ dài ba cạnh của một tam giác và tam giác này đồng dạng với tam giác $B'C'D'$ với tỉ số đồng dạng là $\dfrac{AB \cdot AC \cdot AD}{R^2}$.

**b)** Theo câu a, chú ý $AH = R/2$ ta có:
$$\begin{aligned}
S &= \left(\frac{AB \cdot AC \cdot AD}{R^2}\right)^2 \cdot S(B'C'D') = \left(\frac{AB \cdot AC \cdot AD}{R^2}\right)^2 \cdot \frac{3V(AB'C'D')}{AH} \\
&= \frac{6(AB \cdot AC \cdot AD)^2}{R^5} \cdot \frac{V(AB'C'D')}{V(ABCD)} \cdot V(ABCD) = \frac{6(AB \cdot AC \cdot AD)^2}{R^5} \cdot \frac{AB' \cdot AC' \cdot AD'}{AB \cdot AC \cdot AD} \cdot V \\
&= \frac{6 AB \cdot AC \cdot AD \cdot AB' \cdot AC' \cdot AD'}{R^5} \cdot V = \frac{6R^6}{R^5} \cdot V = 6VR \quad \text{(theo (1))}.
\end{aligned}$$

Công thức Crelle đã được chứng minh với một phương pháp mới. Để kết thúc xin giới thiệu với bạn đọc một vài bài tập mà trong lời giải của chúng công thức Crelle tỏ ra có hiệu lực một cách đặc biệt.

**Bài toán 2.** Cho tam giác đều $ABC$, tâm $O$. Hai điểm $M, N$ không nằm trong mặt phẳng $(ABC)$ và đối xứng với nhau qua $O$. Chứng minh rằng:
$$S(MA, MB, MC) = S(NA, NB, NC).$$
Ở đây, $S(MA, MB, MC)$ và $S(NA, NB, NC)$ theo thứ tự là diện tích của các tam giác có độ dài ba cạnh là $MA, MB, MC$ và $NA, NB, NC$. Sự tồn tại của các tam giác này đã được khẳng định trong bài toán 1.

**Bài toán 3.** Cho tứ diện $ABCD$, thể tích $V$. Gọi $R, r$ theo thứ tự là bán kính của các mặt cầu ngoại tiếp và nội tiếp của tứ diện. Chứng minh rằng:
$$AB \cdot AC \cdot AD \cdot BC \cdot BD \cdot CD \ge 24\frac{R}{r} V^2.$$

[^1]: Crelle A.L. (1780–1855) là nhà toán học Đức, từ 1834 là viện sĩ thông tấn của Viện Hàn lâm Khoa học Pêtecbua (Nga). Năm 1826 sáng lập *Tạp chí Toán học thuần túy và Toán học ứng dụng*.
