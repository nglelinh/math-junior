---
layout: thtt_article
title: "Giải đáp «Thêm dấu hiệu nhận biết hình bình hành» (Số 483) & Kết quả nào?"
slug: 15-sai-lam-o-dau-ket-qua-nao
section: "Sai lầm ở đâu?"
author: "Kihivi, Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)"
issue: 487
month: "01"
year: 2018
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/487/15-sai-lam-o-dau-ket-qua-nao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Thêm dấu hiệu nhận biết hình bình hành

*(Đề đăng trên TH&TT số 483, tháng 9 năm 2017)*

**Trả lời.** Kết luận về vị trí tương đối của $H$ và $K$ trong chứng minh là không chính xác. Ta xây dựng phản ví dụ sau đây.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-22-sai-lam-hinh-binh-hanh.svg' | relative_url }}" alt="Phản ví dụ hình thang cân ADBE với điểm C đối xứng với E qua BD">
  <figcaption>Phản ví dụ tứ giác $ABCD$ có $AB = CD$ và $\widehat{BAD} = \widehat{BCD}$ nhưng không phải hình bình hành</figcaption>
</figure>

Xét hình thang cân $ADBE$. Gọi $C$ là điểm đối xứng với $E$ qua $BD$. Từ tính chất đối xứng và tính chất của hình thang cân, ta có:

$$\begin{aligned}
AB &= DE \quad \text{(hai đường chéo hình thang cân)}, \\
DE &= DC \quad \text{(tính chất đối xứng)},
\end{aligned}$$

suy ra $AB = CD$.

Lại có:

$$\begin{aligned}
\widehat{BCD} &= \widehat{BED} \quad \text{(tính chất đối xứng)}, \\
\widehat{BED} &= \widehat{DAB} \quad \text{(tính chất hình thang cân)},
\end{aligned}$$

do đó $\widehat{BAD} = \widehat{BCD}$.

Như vậy, ta vừa xây dựng tứ giác $ABCD$ có một cặp cạnh đối bằng nhau, một cặp góc đối bằng nhau nhưng không phải hình bình hành. Trong phản ví dụ này, có thể thấy vị trí tương đối của $H$ và $K$ đối với $AD$ và $BC$ không giống nhau.

**Nhận xét.** Có ít bạn tham gia làm bài này và không có bạn nào phát hiện đúng sai lầm.

*Kihivi*

## Kết quả nào?

Trong giờ bài tập ở lớp 11A1, thầy giáo đưa ra bài toán sau đây:

*Cho cấp số cộng $(u_n)$ có tổng $n$ số hạng đầu $S_n = 2n^2 - n + 1,\; \forall n \in \mathbb{N}^*$. Tính $u_{10} + u_{11} + \dots + u_{100}$.*

Dưới đây là lời giải của ba bạn học sinh.

### Lời giải của bạn Tuyết Trinh
Ta có:

$$\begin{aligned}
S_{100} &= u_1 + u_2 + \dots + u_8 + u_9 + \dots + u_{99} + u_{100} = 2 \cdot 100^2 - 100 + 1 = 19901, \\
S_9 &= u_1 + u_2 + \dots + u_8 + u_9 = 2 \cdot 9^2 - 9 + 1 = 154.
\end{aligned}$$

Vậy $u_{10} + u_{11} + \dots + u_{100} = S_{100} - S_9 = 19901 - 154 = 19747$.

### Lời giải của bạn Hương Giang
Ta có:

$$\begin{aligned}
u_1 &= S_1 = 2 \cdot 1^2 - 1 + 1 = 2; \\
u_1 + u_2 &= S_2 = 2 \cdot 2^2 - 2 + 1 = 7 \Rightarrow u_2 = 7 - u_1 = 7 - 2 = 5; \\
d &= u_2 - u_1 = 5 - 2 = 3.
\end{aligned}$$

Vậy

$$\begin{aligned}
u_{10} + \dots + u_{100} &= (u_1 + \dots + u_{10} + \dots + u_{99} + u_{100}) - (u_1 + \dots + u_8 + u_9) \\
&= S_{100} - S_9 = \frac{100}{2}(2u_1 + 99d) - \frac{9}{2}(2u_1 + 8d) \\
&= \frac{100}{2}(2 \cdot 2 + 99 \cdot 3) - \frac{9}{2}(2 \cdot 2 + 8 \cdot 3) = 14924.
\end{aligned}$$

### Lời giải của bạn Minh Quang
Ta có: $u_1 = S_1 = 2$;

$$u_n = S_n - S_{n-1} = (2n^2 - n + 1) - \big[2(n - 1)^2 - (n - 1) + 1\big] = 4n - 3,\; \forall n \ge 2;$$

$$u_9 = 4 \cdot 9 - 3 = 33;\quad u_{100} = 4 \cdot 100 - 3 = 397.$$

Vậy

$$\begin{aligned}
u_{10} + u_{11} + \dots + u_{100} &= S_{100} - S_9 = \frac{100}{2}(u_1 + u_{100}) - \frac{9}{2}(u_1 + u_9) \\
&= \frac{100}{2}(2 + 397) - \frac{9}{2}(2 + 33) = \frac{39585}{2}.
\end{aligned}$$

*Theo bạn, bạn nào đúng, kết quả của bạn thế nào?*

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*
