---
layout: thtt_article
title: "Tiếng Anh qua các bài toán (Bài số 111 – Bài dịch số 109)"
slug: "tieng-anh-qua-cac-bai-toan-111"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Hồ Hải"
issue: 570
month: 12
year: 2024
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/570/tieng-anh-qua-cac-bai-toan-111/
---

### Bài số 111

**PROBLEM.** *The square $ABCD$ has area $80$. The points $E, F, G$ and $H$ are on the sides of the square so that $AE = BF = CG = DH$. How big is the area of the grey part, if $AE = 3EB$?*

**Solution.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-09-1.svg' | relative_url }}" alt="Hình vuông ABCD với hai tam giác tô đậm EOH và GFO">
</figure>

Let $O$ be the intersection between $HF$ and $GE$. We can show that the areas of $AEOH, EBFO, FCGO, GDHO$ are $\dfrac{1}{4}$ the area of the square; and that the areas of $EOH, GFO$ are equal. (Why?) The area of $AHE$ is:
$$\frac{1}{2}AE \times AH = \frac{1}{2} \times \frac{3}{4}AB \times \frac{1}{4}AD = \frac{3}{32}\text{ area of the square.}$$
Therefore, the area of the grey part is:
$$2 \times \left(\frac{1}{4} - \frac{3}{32}\right) = \frac{5}{16}\text{ area of the square,}$$
which is $25$.

*Remark:* This exercise is selected and adapted from a Kangaroo Math test.

**Từ vựng:**
- `square`: hình vuông
- `side`: cạnh
- `area`: diện tích

*— Nguyen Phu Hoang Lan (University of Education, VNU, Hanoi)*

---

### Bài dịch số 109

**BÀI TOÁN.** *Một thầy giáo có $12$ món quà, trong đó có $4$ món quà loại I và $8$ món quà loại II. Thầy giáo đặt quà vào $12$ cái hộp giống hệt nhau, sau đó gói lại theo cách giống hệt nhau. Thầy chọn ngẫu nhiên các hộp rồi đưa cho $3$ em học sinh, mỗi em sẽ nhận được $4$ hộp quà. Tính xác suất để mỗi học sinh nhận được cả quà loại I và quà loại II.*

**Lời giải.** Số cách mà mỗi học sinh nhận được $4$ hộp quà là $C_{12}^4 \times C_8^4$.

Kí hiệu $3$ học sinh được nhận quà là $A, B, C$. Có $3$ trường hợp mà ba học sinh nhận được quà loại I như sau: $(1, 1, 2),\ (1, 2, 1),$ và $(2, 1, 1)$. Trường hợp $(1, 1, 2)$ nghĩa là $A$ nhận được $1$ hộp quà loại I, $B$ nhận được $1$ hộp quà loại I và $C$ nhận được $2$ hộp quà loại I.

Trong trường hợp $(1, 1, 2)$ thì số cách chọn là $(C_4^1 \times C_8^3) \times (C_3^1 \times C_5^3)$.

Bởi tính đối xứng, ta thấy số cách mà mỗi học sinh sẽ nhận được cả hai loại quà là $3 \times (C_4^1 \times C_8^3) \times (C_3^1 \times C_5^3)$. Do đó xác suất cần tìm là:
$$\frac{3 \times (C_4^1 \times C_8^3) \times (C_3^1 \times C_5^3)}{C_{12}^4 \times C_8^4} = \frac{32}{55}.$$

*Lưu ý:* Bài tập này được sưu tầm, chuyển thể và dịch từ đề thi mẫu HAS tháng 8 năm 2024 (Đại học Quốc gia Hà Nội, Việt Nam).

*Nhận xét:* Kỳ này bạn Nguyễn Hùng Cường (Bình Định) và bạn Lê Bạch Hải Đăng (TP. Graz, Cộng hòa Áo) có bài dịch tốt.

*— Hồ Hải (Hà Nội)*
