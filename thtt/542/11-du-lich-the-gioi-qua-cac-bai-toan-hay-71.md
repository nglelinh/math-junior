---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay: Giải bài toán 71 – Đề bài toán 73"
slug: du-lich-the-gioi-qua-cac-bai-toan-hay-71
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng, Khánh Hữu"
issue: 542
month: 8
year: 2022
magazine_pages: "46"
pages: "48"
lang: vi
permalink: /thtt/542/du-lich-the-gioi-qua-cac-bai-toan-hay-71/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/542/photos/sec-du-lich.webp' | relative_url }}" alt="Du lịch thế giới qua các bài toán hay">
</figure>

## BÀI TOÁN 71 *(Thi HSG Bắc Kinh, Trung Quốc, 1971)*
*Cho elip có phương trình*
$$\frac{(x - 19)^2}{19} + \frac{(y - 98)^2}{19} = 1998.$$
*(Thực chất đây là đường tròn / elip đặc biệt có hai trục bằng nhau).* *Gọi $R_1, R_2, R_3, R_4$ lần lượt là diện tích các phần elip nằm trong góc phần tư thứ nhất, thứ hai, thứ ba, thứ tư tương ứng trên đồ thị. Hãy xác định giá trị $R_1 - R_2 + R_3 - R_4$.*

**Lời giải.** Ta viết lại phương trình elip:
$$\frac{(x - 19)^2}{19 \cdot 1998} + \frac{(y - 98)^2}{19 \cdot 1998} = 1.$$
Rõ ràng elip có tâm là điểm $(19; 98)$ và elip có trục đối xứng là hai đường nét đứt như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/542/figures/fig-11-1.svg' | relative_url }}" alt="Phân chia các miền diện tích R1, R2, R3, R4 và A, B, C, D, E của elip">
</figure>

Ta kí hiệu các miền của elip giữa các trục đối xứng và các trục tọa độ là $A, B, C, D, E$ như hình vẽ và kí hiệu $S$ là tổng diện tích của elip. Khi đó ta có:
$$R_1 = \frac{S}{4} + A + C + D; \quad R_2 = \frac{S}{4} - A + B;$$
$$R_3 = \frac{S}{4} - B - C - E; \quad R_4 = \frac{S}{4} - D + E$$
và $R_1 - R_2 + R_3 - R_4$ có thể được viết lại thành:
$$\begin{aligned}
R_1 - R_2 + R_3 - R_4 &= \left(\frac{S}{4} + A + C + D\right) - \left(\frac{S}{4} - A + B\right) + \left(\frac{S}{4} - B - C - E\right) - \left(\frac{S}{4} - D + E\right) \\
&= 2A - 2B + 2D - 2E.
\end{aligned}$$
Nhưng do elip nhận các trục đối xứng làm trục đối xứng nên ta có: $A = C + E$, $D = B + C$. Vì vậy:
$$R_1 - R_2 + R_3 - R_4 = 2A - 2B + 2D - 2E = 4C.$$
Vì $C$ được giới hạn bởi các trục tọa độ và các trục đối xứng có phương trình $x = 19, y = 98$ nên $C$ có diện tích là: $19 \cdot 98 = 1862$.

Vậy $R_1 - R_2 + R_3 - R_4 = 4 \cdot 1862 = 7448$ (đvdt).

**Nhận xét.** Rất tiếc là không có bạn nào gửi lời giải về Tòa soạn cho bài toán này.

*NHƯ HOÀNG*

---

## BÀI TẬP ĐỀ NGHỊ
*(Gửi lời giải về Tòa soạn TH&TT trước ngày 30.9.2022)*

**BÀI TOÁN 73.** *Cho tam giác $ABC$ vuông tại $A$; $D$ là chân đường cao qua $A$. Đường thẳng nối tâm các đường tròn nội tiếp các tam giác $ABD$ và $ACD$ cắt $AB, AC$ lần lượt tại $K$ và $L$. Gọi $S$ và $T$ lần lượt là diện tích tam giác $ABC$ và $AKL$. Chứng minh $S \ge 2T$.*

*KHÁNH HỮU (Hà Nội)*
