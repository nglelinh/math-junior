---
layout: thtt_article
title: "Tiếng Anh qua các bài toán – Bài số 39 & Bài dịch số 36"
slug: 12-tieng-anh-qua-cac-bai-toan-bai-so-39
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải (Hà Nội)"
issue: 498
month: "12"
year: 2018
magazine_pages: "43"
pages: [45, 53]
lang: vi
permalink: /thtt/498/12-tieng-anh-qua-cac-bai-toan-bai-so-39/
---

## Bài số 39

**Problem.** *A library contains 4 identical copies of book A, 2 identical copies of book B and 5 identical copies of book C. These 11 books are arranged on a shelf in the library. Calculate the number of different arrangements if all the books A are next to each other and none of the books B are next to each other.*

**Solution.** There are several solutions for this problem. We will present one using the insert method. When we put 5 C's together, we have 6 places to insert `(AAAA)`: `_ C _ C _ C _ C _ C _`. When we insert `(AAAA)`, e.g. `_ C _ C _ (AAAA) _ C _ C _ C _`, we create 7 places to put B's. We choose one place to insert the first B, e.g. `_ C _ C _ (AAAA) _ C B C _ C _`, the second B has 6 places to go. So the number of arrangements is $\dfrac{6 \cdot 7 \cdot 6}{2} = 126$. We need to divide by 2 because when we permute two identical books B's, we do not create any new arrangement.

**Remark.** The above problem is part of a problem in an A-level math examination.

### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
| --- | --- |
| Identical | giống hệt nhau |
| Arrangement | sự sắp xếp |
| Insert | nhét vào |
| Permute | hoán đổi vị trí |

*Translated by Nguyễn Phú Hoàng Lan (College of Science – Vietnam National University, Hanoi)*

## Bài dịch số 36

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/photos/header-bai-dich-36.webp' | relative_url }}" alt="Mục Bài dịch số 36">
</figure>

**Bài toán.** *Cho đồ thị hàm số bậc ba $y = f(x) = ax^3 + bx^2 + cx + d$ ($a$ khác không). Tìm số nghiệm của phương trình $f(f(x)) = 0$ $(1)$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/figures/hinh-20-bai-dich-36-do-thi.svg' | relative_url }}" alt="Đồ thị hàm số bậc ba bài dịch số 36">
</figure>

**Lời giải.** Xét phương trình $f(t) = 0$ $(2)$. Từ đồ thị ta thấy phương trình $(2)$ có ba nghiệm phân biệt $t = 0,\; t = c_0,\; t = -c_0$ (trong đó $c_0 \approx 1{,}7$).

Do đó số nghiệm thực của phương trình $f(f(x)) = 0$ cũng chính là số nghiệm thực phân biệt của ba phương trình $f(x) = 0,\; f(x) = c_0,\; f(x) = -c_0$. Dễ thấy ba đường nằm ngang $y = 0,\; y = c_0,\; y = -c_0$ cắt đồ thị tại 9 điểm phân biệt. Từ đó phương trình $(1)$ có 9 nghiệm thực phân biệt.

*Lưu ý:*
- Tác giả đã sưu tầm bài toán, hình vẽ đồ thị từ một số nhóm học tập.
- Chúng ta có thể sử dụng tính chất tăng/giảm của hàm số bậc ba để thấy rõ lí do vì sao ba đường nằm ngang $y = 0,\; y = c_0,\; y = -c_0$ cắt đồ thị tại 9 điểm phân biệt.

*(Tòa soạn biểu dương các bạn gửi bài dịch tốt và sớm từ Hà Nội, Hưng Yên, Bắc Ninh, Hà Tĩnh, Thừa Thiên Huế, Bến Tre.)*

*Hồ Hải (Hà Nội)*
