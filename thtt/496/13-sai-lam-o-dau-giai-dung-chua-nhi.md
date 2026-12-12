---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đúng chưa nhỉ? & Diện tích toàn phần tứ diện"
issue: 496
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Xuân Bình"
pages: "47"
permalink: /thtt/496/13-sai-lam-o-dau-giai-dung-chua-nhi/
lang: vi
---

<figure class="thtt-fig thtt-fig-banner">
  <img src="{{ '/public/thtt/496/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp: Giải đúng chưa nhỉ?

*(Đề đăng trên TH&TT số 492, tháng 6 năm 2018)*

**Phân tích.** Bạn học sinh đó đã giải xác định phần thực, phần ảo sai. Cụ thể ta luôn có
$$a + bi = c + di \Leftrightarrow \begin{cases} a = c \\ b = d \end{cases}$$
với $a, b, c, d$ là **số thực**.

Trong lời giải của bạn học sinh thì vì $z$ là số phức nên $z^3 - 3z^2 + 5z$ và $z^2 - 3z + 5$ là các số phức (có thể không là các số thực) nên không áp dụng được kết quả trên. Do đó lời giải là không đúng, dẫn đến thiếu nghiệm!

**Lời giải đúng.** Biến đổi phương trình:
$$z^3 - (3 + i)z^2 + (5 + 3i)z - 5i = 0$$
$$\Leftrightarrow z^3 - 3z^2 + 5z - i(z^2 - 3z + 5) = 0$$
$$\Leftrightarrow (z - i)(z^2 - 3z + 5) = 0 \Leftrightarrow \left[\begin{array}{l} z = i \\ z = \dfrac{3 \pm i\sqrt{11}}{2}. \end{array}\right.$$
Vậy phương trình đã cho có ba nghiệm:
$$z_1 = i, \qquad z_{2,3} = \frac{3}{2} \pm \frac{\sqrt{11}}{2}i.$$

*Nhận xét:* Các bạn tham gia bài này đều phát hiện đúng sai lầm và đưa ra lời giải đúng. Khen ngợi các bạn ở Hưng Yên, Thừa Thiên Huế, Bến Tre, Sóc Trăng, Hà Nội. — *KIHIVI*

---

## Sai ở đâu? Sửa cho đúng!

Trong tiết học hình ở lớp 11A, thầy giáo ra đề toán:

**Bài toán.** Cho tứ diện $ABCD$ có $CD = \sqrt{2}$; $AC = AD = BC = BD = 1$. Hãy xác định độ dài cạnh $AB$ để diện tích toàn phần của tứ diện $ABCD$ đạt giá trị lớn nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/hinh-24-sai-lam-tu-dien.svg' | relative_url }}" alt="Hình vẽ tứ diện ABCD">
  <figcaption>Tứ diện $ABCD$ với $CD = \sqrt{2}$, $AC = AD = BC = BD = 1$</figcaption>
</figure>

Một bạn đã giải bài này như sau:

*Lời giải.* Các tam giác $ACD$ và $BCD$ có diện tích không đổi nên diện tích toàn phần của tứ diện $ABCD$ lớn nhất khi $S_{ABC} + S_{ABD}$ lớn nhất. Đặt $AB = 2x$ ($0 < x < 1$). Gọi $K$ là trung điểm của $AB$. Ta có $\triangle ABC$ cân tại $C$ nên $CK$ cũng là đường cao. Do đó:
$$CK^2 = AC^2 - AK^2 = 1 - x^2.$$
Vì vậy:
$$S_{ABC} = S_{ABD} = \frac{1}{2}AB \cdot CK = x\sqrt{1 - x^2} \le \frac{x^2 + (1 - x^2)}{2} = \frac{1}{2}.$$
Dấu "$=$" xảy ra khi và chỉ khi $x = \dfrac{\sqrt{2}}{2}$ (thỏa mãn điều kiện $0 < x < 1$). Vậy diện tích toàn phần của tứ diện $ABCD$ đạt giá trị lớn nhất khi $AB = 2x = \sqrt{2}$.

*Theo bạn lời giải trên đúng chưa? Nếu chưa thì lời giải của bạn thế nào?*

*Nguyễn Xuân Bình*
