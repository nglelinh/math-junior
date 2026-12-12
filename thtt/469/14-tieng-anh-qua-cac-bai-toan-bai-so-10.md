---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 10 & Bài dịch số 7"
slug: 14-tieng-anh-qua-cac-bai-toan-bai-so-10
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội) & Hồ Hải (Hà Nội)"
issue: 469
month: "07"
year: 2016
magazine_pages: "38"
pages: [40]
lang: vi
permalink: /thtt/469/14-tieng-anh-qua-cac-bai-toan-bai-so-10/
---

## BÀI SỐ 10

**Problem.** Given a $18$-by-$24$ rectangle. How many squares will be passed through by a diagonal of the rectangle?

**Solution.** Consider a $3$-by-$4$ rectangle. A diagonal of this small rectangle will pass through $6$ squares (Figure 1). Now, a diagonal of a $18$-by-$24$ rectangle will go through $6$ small $3$-by-$4$ rectangles (Figure 2). And therefore it will pass through $6 \times 6 = 36$ squares.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/469/figures/hinh-english-fig1-fig2.svg' | relative_url }}" alt="Figure 1 (3-by-4 rectangle) và Figure 2 (đường chéo đi qua các khối 3-by-4)">
  <figcaption>Figure 1 &amp; Figure 2</figcaption>
</figure>

**Further questions.**

1. In the above problem, we can reduce to a small rectangle ($3$-by-$4$) and then we can count very easily. How about a $17$-by-$25$ rectangle? *(Hint: you can use coordinate geometry)*
2. How about we replace a rectangle by a $3$-by-$4$-by-$5$ cuboid?

*(The readers are encouraged to answer the further questions.)*

### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
| --- | --- |
| 3-by-4 rectangle | hình chữ nhật kích thước $3 \times 4$ |
| square | hình vuông |
| diagonal | đường chéo |
| pass through | đi xuyên qua |
| figure | hình vẽ |
| reduce | thu về, quy về |
| count | đếm |
| hint | gợi ý |
| coordinate geometry | hình học giải tích |
| cuboid | khối chữ nhật |

**NGUYỄN PHÚ HOÀNG LÂN** *(Trường ĐHKHTN, ĐHQG Hà Nội)*

---

## BÀI DỊCH SỐ 7

**Bài toán.** Cho một mảnh giấy hình chữ nhật kích thước $15\text{ cm} \times 20\text{ cm}$, ta gấp nó dọc theo một đường chéo. Tính diện tích phần chung của hai nửa mảnh giấy. *(Câu 12, Đề thi HOMC 2014).*

*Chú ý:* HOMC: Cuộc thi học sinh giỏi Toán Hà Nội mở rộng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/469/figures/hinh-bai-dich-7.svg' | relative_url }}" alt="Hình chữ nhật ABCD gấp dọc theo đường chéo BD">
  <figcaption>Hình minh họa Bài dịch số 7</figcaption>
</figure>

**Lời giải.** Chúng ta cần tính diện tích của tam giác $BFD$. Sử dụng tính chất $AB = ED$, dễ thấy hai tam giác $ABF$ và $EDF$ bằng nhau (g.c.g). Do đó tam giác $FBD$ cân với cạnh đáy là $BD$. Gọi $FG$ là đường cao của tam giác $FBD$.

Trong tam giác vuông $FGD$, có $GD = \dfrac{BD}{2} = \dfrac{25}{2}$ và $\cos D_2 = \dfrac{AD}{BD} = \dfrac{20}{25} = \dfrac{4}{5}$.

Từ đó

$$FD = \frac{GD}{\cos D_2} = \frac{25}{2} \cdot \frac{5}{4} = \frac{125}{8}.$$

Vì vậy diện tích của tam giác $BFD$ bằng $\dfrac{1}{2} \cdot AB \cdot FD = \dfrac{1875}{16}\text{ (cm}^2\text{)}$.

*Nhận xét.* Các bạn có lời dịch chuẩn xác hơn cả đến từ Hà Nội, Bắc Ninh, Hưng Yên, Nghệ An, Cà Mau, Vĩnh Long.

**HỒ HẢI** *(Hà Nội)*
