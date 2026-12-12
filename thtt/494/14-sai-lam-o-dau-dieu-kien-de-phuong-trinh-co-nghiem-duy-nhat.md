---
layout: thtt_article
title: "Sai lầm ở đâu?: Điều kiện để phương trình có nghiệm duy nhất!"
slug: 14-sai-lam-o-dau-dieu-kien-de-phuong-trinh-co-nghiem-duy-nhat
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Anh Vũ (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định)"
issue: 494
month: "08"
year: 2018
magazine_pages: "47"
pages: [51]
lang: vi
permalink: /thtt/494/14-sai-lam-o-dau-dieu-kien-de-phuong-trinh-co-nghiem-duy-nhat/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Mục Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: GIÁ TRỊ NHỎ NHẤT CỦA $F$ ĐÚNG HAY SAI
*(Đề đăng trên TH&TT số 490, tháng 4 năm 2018)*

**Phân tích sai lầm.** Bạn *Dương* chứng minh được $F \ge -8$, và chỉ ra rằng $F = -8$ khi $x = -2 \Rightarrow y = -4$. Tuy nhiên, ta phải hiểu rằng $x, y$ thỏa mãn

$$\begin{cases} x^3 - 3y = 1 + 3y^2 \\ y^3 + 3x^2 = 3x - 1, \end{cases}$$

chứ không chỉ đơn thuần $y = x - 2$.

Với $x = -2, y = -4$ thì hệ $\begin{cases} x^3 - 3y = 1 + 3y^2 \\ y^3 + 3x^2 = 3x - 1 \end{cases}$ không được nghiệm đúng. Vì thế, với $x, y$ thỏa mãn $\begin{cases} x^3 - 3y = 1 + 3y^2 \\ y^3 + 3x^2 = 3x - 1 \end{cases}$ thì $F = 2x^2 - y^2 > -8$. Tức là $-8$ không phải là giá trị nhỏ nhất của $F$. Đến đây ta cũng không thể kết luận rằng $F$ không có giá trị nhỏ nhất, mà chỉ có thể kết luận rằng nếu $F$ có giá trị nhỏ nhất thì giá trị nhỏ nhất đó lớn hơn $-8$.

**Lời giải đúng.** Ta có:

$$\begin{aligned}
\begin{cases} x^3 - 3y = 1 + 3y^2 \\ y^3 + 3x^2 = 3x - 1 \end{cases}
&\Leftrightarrow \begin{cases} x^3 = 3y^2 + 3y + 1 \\ -3x^2 + 3x - 1 = y^3 \end{cases} \\
&\Leftrightarrow \begin{cases} x^3 - 3x^2 + 3x - 1 = y^3 + 3y^2 + 3y + 1 \\ -3x^2 + 3x - 1 = y^3 \end{cases} \\
&\Leftrightarrow \begin{cases} (x - 1)^3 = (y + 1)^3 \\ -3x^2 + 3x - 1 = y^3 \end{cases}
\Leftrightarrow \begin{cases} x - 1 = y + 1 \\ -3x^2 + 3x - 1 = y^3 \end{cases} \\
&\Leftrightarrow \begin{cases} y = x - 2 \\ -3x^2 + 3x - 1 = (x - 2)^3 \end{cases}
\Leftrightarrow \begin{cases} x^3 - 3x^2 + 9x - 7 = 0 \\ y = x - 2 \end{cases} \\
&\Leftrightarrow \begin{cases} (x - 1)\bigl((x - 1)^2 + 6\bigr) = 0 \\ y = x - 2 \end{cases}
\Leftrightarrow \begin{cases} x = 1 \\ y = -1. \end{cases}
\end{aligned}$$

Do đó $F = 2x^2 - y^2 = 2 \cdot 1^2 - (-1)^2 = 1$.

Vậy $\min F = 1$. Đạt được khi $x = 1, y = -1$.

**Nhận xét.** Các bạn tham gia bài này đều phát hiện được sai lầm và đưa ra lời giải đúng. *(Khen thưởng các bạn đọc từ Hưng Yên, Hà Nội, Bến Tre.)*

*KIHIVI*

---

## ĐIỀU KIỆN ĐỂ PHƯƠNG TRÌNH CÓ NGHIỆM DUY NHẤT!

Trong tiết ôn tập ở lớp 10A1, thầy giáo nêu ra bài tập sau:

*Cho phương trình*

$$\frac{x - m}{(x - 2)^2} + \frac{3 - x}{x - 2} = 1 \quad (m \text{ là tham số}) \quad (1).$$

*Hãy tìm tất cả các giá trị $m$ để phương trình (1) có nghiệm duy nhất.*

Sau một lúc suy nghĩ, *Quỳnh* đã xung phong lên bảng giải. Sau đây là lời giải của *Quỳnh*.

ĐK: $x \neq 2$.

Khi đó $(1) \Leftrightarrow x - m + (3 - x)(x - 2) = (x - 2)^2 \Leftrightarrow 2x^2 - 10x + 10 + m = 0 \quad (2)$.

Để phương trình (1) có nghiệm duy nhất khi và chỉ khi phương trình (2) có nghiệm kép khác $2$, điều kiện này tương đương với

$$\begin{cases} \Delta' = (-5)^2 - 2(10 + m) = 0 \\ 2 \cdot 2^2 - 10 \cdot 2 + 10 + m \neq 0 \end{cases} \Leftrightarrow \begin{cases} m = \dfrac{5}{2} \\ m \neq 2 \end{cases} \Leftrightarrow m = \frac{5}{2}.$$

Vậy chỉ có một giá trị $m = \dfrac{5}{2}$ thỏa mãn yêu cầu bài toán. *(Bản in ghi nhầm $m = \dfrac{2}{5}$ ở dòng kết luận.)*

Sau khi lời giải của *Quỳnh* được trình bày xong, cả lớp tỏ vẻ thán phục cho sự gọn gàng và lôgic của nó.

**Theo bạn thì lời giải trên đúng chưa?**

*NGUYỄN ANH VŨ (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định)*
