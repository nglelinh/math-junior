---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 561 – Bài toán về số phức!)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Văn Xá"
issue: 565
month: 7
year: 2024
magazine_pages: "47, 46"
pages: "47, 46"
lang: vi
permalink: /thtt/565/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/565/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### GIẢI ĐÁP: TIẾP TUYẾN CỦA ĐƯỜNG TRÒN ĐI QUA MỘT ĐIỂM
*(Đề đăng trên TH&TT số 561, tháng 3 năm 2024)*

**Phân tích sai lầm.**
- Lời giải của bạn *Tuấn* sai vì chưa xét trường hợp đường thẳng $x + 3 = 0$ có là tiếp tuyến của đường tròn $(C)$ hay không.
- Lời giải của bạn *Dung* sai do giải phương trình $-4ab + 3b^2 = 0 \Rightarrow -4a + 3b = 0$ thiếu trường hợp $b = 0$.

**Lời giải đúng.** Phương trình đường tròn $(C): (x - 2)^2 + (y + 3)^2 = 25$ có tâm $I(2; -3)$, bán kính $R = 5$.
Gọi $\vec{n} = (a; b)$ là vectơ pháp tuyến của đường thẳng $(\Delta)$ đi qua $A(-3; 7)$:
$$a(x + 3) + b(y - 7) = 0 \Leftrightarrow ax + by + 3a - 7b = 0.$$
$(\Delta)$ là tiếp tuyến của $(C)$ khi và chỉ khi:
$$d(I, \Delta) = R \Leftrightarrow \frac{|a\cdot 2 + b\cdot(-3) + 3a - 7b|}{\sqrt{a^2 + b^2}} = 5 \Leftrightarrow \frac{|5a - 10b|}{\sqrt{a^2 + b^2}} = 5 \Leftrightarrow |a - 2b| = \sqrt{a^2 + b^2}$$
$$\Leftrightarrow (a - 2b)^2 = a^2 + b^2 \Leftrightarrow -4ab + 3b^2 = 0 \Leftrightarrow b(-4a + 3b) = 0 \Leftrightarrow \left[\begin{aligned} b &= 0 \\ -4a + 3b &= 0 \end{aligned}\right.$$
- Với $b = 0$, chọn $a = 1 \Rightarrow (\Delta): x + 3 = 0$.
- Với $-4a + 3b = 0$, chọn $a = 3 \Rightarrow b = 4 \Rightarrow (\Delta): 3x + 4y - 19 = 0$.

Vậy đường tròn $(C)$ có hai tiếp tuyến đi qua $A(-3; 7)$ là $x + 3 = 0$ và $3x + 4y - 19 = 0$.

*Nhận xét (Kihivi):* Hoan nghênh các bạn Huỳnh Trịnh Vĩnh Phú (TP.HCM), Hà Phương Anh (Phú Thọ), Nguyễn Trần Ngọc Thiện và Nguyễn Hùng Cường (Bình Định) đã phát hiện sai lầm và giải đúng.

### BÀI TOÁN VỀ SỐ PHỨC!

**Bài toán.** *Xét các số phức $z, w$ thỏa mãn $|w| = 6$, $|iw - \overline{z}| = 10$ và $z\cdot w$ là số thực. Gọi $M, m$ lần lượt là giá trị lớn nhất, giá trị nhỏ nhất của biểu thức $P = |i(\overline{z} + 1) - w|$. Hiệu $M - m$ thuộc khoảng nào sau đây?*
- **A.** $\left(\dfrac{1}{2}; 3\right)$
- **B.** $(3; 10)$
- **C.** $(10; 16)$
- **D.** $(16; 25)$

**Lời giải của bạn Ngọc Lan.** Gọi $w = a + bi$, $z = x + yi$ ($a, b, x, y \in \mathbb{R}$). Ta có:
$$\begin{cases} |w| = 6 \\ |iw - \overline{z}| = 10 \\ z\cdot w \in \mathbb{R} \end{cases} \Leftrightarrow \begin{cases} a^2 + b^2 = 36 \\ (-x - b)^2 + (a + y)^2 = 100 \\ ay + bx = 0 \end{cases} \Leftrightarrow \begin{cases} a^2 + b^2 = 36 \\ x^2 + y^2 = 64 \\ ay + bx = 0 \end{cases}.$$
Suy ra $|z| = \sqrt{x^2 + y^2} = 8$. Ta có:
$$P = |i(\overline{z} + 1) - w| \le |i\cdot\overline{z}| + |-w| + |i| = 8 + 6 + 1 = 15 \Rightarrow M = \max P = 15.$$
Lại có:
$$P = |i(\overline{z} + 1) - w| = |(i\cdot\overline{z} - w) + i| \ge ||i\cdot\overline{z}| - |w|| - |i| = |8 - 6| - 1 = 1 \Rightarrow m = \min P = 1.$$
Vậy $M - m = 14 \in (10; 16)$. Chọn đáp án **C**.

*Theo các bạn, đáp số của bạn Ngọc Lan có đúng không?*

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*
