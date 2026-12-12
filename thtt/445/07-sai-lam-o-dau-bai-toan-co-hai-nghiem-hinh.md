---
layout: thtt_article
title: "Giải đáp «Lời giải đã hoàn chỉnh chưa?» (Số 442) & Bài toán có hai nghiệm hình?"
slug: "07-sai-lam-o-dau-bai-toan-co-hai-nghiem-hinh"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Đào Chí Thanh"
issue: 445
month: "07"
year: 2014
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/445/07-sai-lam-o-dau-bai-toan-co-hai-nghiem-hinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/photos/header-sai-lam.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp: Lời giải đã hoàn chỉnh chưa? *(Đề đăng trên TH&amp;TT số 442, tháng 4 năm 2014)*

Lời giải của bạn học sinh đó chưa hoàn chỉnh, bởi vì lời giải đó chỉ đúng trong trường hợp $E$ nằm giữa $O$ và $B$; $F$ nằm giữa $O$ và $D$. Lời giải này còn thiếu trường hợp $E$ nằm giữa $O$ và $D$; $F$ nằm giữa $O$ và $B$.

**Lời giải hoàn chỉnh:** Xét hai trường hợp.

- *Trường hợp 1.* $E$ nằm giữa $O$ và $B$; $F$ nằm giữa $O$ và $D$ (đã chứng minh).
- *Trường hợp 2.* $E$ nằm giữa $O$ và $D$; $F$ nằm giữa $O$ và $B$ (hình vẽ dưới).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/figures/sai-lam-442-hbh.svg' | relative_url }}" alt="Hình bình hành ABCD với E thuộc OD, F thuộc OB">
  <figcaption>Trường hợp 2: $E$ nằm giữa $O$ và $D$; $F$ nằm giữa $O$ và $B$</figcaption>
</figure>

Từ giả thiết $BE = DF \implies BF + FE = DE + EF \implies BF = DE$. Do $OB = OD$ nên

$$OF = OB - BF = OD - DE = OE.$$

Tứ giác $AECF$ là hình bình hành do có hai đường chéo cắt nhau tại trung điểm $O$ của mỗi đường. Vậy $AF \parallel CE$ (đpcm).

**Nhận xét.** Các bạn có lời bình tốt, gửi bài về Tòa soạn sớm hơn cả: *Nguyễn Duy Khương* (Hà Nội), *Nguyễn Ngọc Thanh Tâm* (Thái Nguyên), *Đinh Trung Thành* (Phú Thọ), *Trần Văn Hải* (Hưng Yên), *Nguyễn Văn Cường* (An Giang).

*NGỌC HIỂN*

---

## Bài toán có hai nghiệm hình?

**Trong giờ học toán thầy giáo cho bài tập sau:**

*Trong mặt phẳng $Oxy$ cho tam giác $ABC$ có đỉnh $B(1; 2)$ và đường phân giác trong $AK$ có PT: $2x + y - 1 = 0$. Biết khoảng cách từ $C$ đến $AK$ bằng hai lần khoảng cách từ $B$ đến $AK$ và điểm $C$ nằm trên trục tung. Xác định tọa độ đỉnh $A$, đỉnh $C$.*

**Sau đây là lời giải của bạn Hùng:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/figures/sai-lam-445-tam-giac.svg' | relative_url }}" alt="Tam giác ABC với đường phân giác trong AK">
  <figcaption>Hình vẽ trong lời giải của bạn Hùng</figcaption>
</figure>

Khoảng cách từ $B$ đến $AK$ là: $d(B; AK) = \dfrac{3}{\sqrt{5}}$.

Giả sử $C$ có tọa độ $(0; c)$, theo đề bài ta có:

$$d(C; AK) = 2d(B; AK) \Leftrightarrow 2 \cdot \frac{3}{\sqrt{5}} = \frac{|c - 1|}{\sqrt{5}} \Leftrightarrow |c - 1| = 6 \Leftrightarrow c = 7 \text{ hoặc } c = -5.$$

Với $c = 7$, điểm $C$ có tọa độ $(0; 7)$ thì $B$ và $C$ nằm cùng phía đối với phân giác $AK$ (loại).

Với $c = -5$, điểm $C$ có tọa độ $(0; -5)$. Khi đó: Giả sử $A(a; 1 - 2a)$. Do $AK$ là phân giác trong của tam giác $ABC$ nên $\dfrac{AB}{AC} = \dfrac{BK}{CK} = \dfrac{BH}{CE} = \dfrac{1}{2}$. Suy ra $4AB^2 = AC^2$ hay

$$4\left((1 - a)^2 + (1 + 2a)^2\right) = a^2 + (6 - 2a)^2 \Leftrightarrow 15a^2 + 32a - 28 = 0 \Leftrightarrow \left[\begin{array}{l} a = \dfrac{2}{3} \\ a = -\dfrac{14}{5} \end{array}\right. \implies \left[\begin{array}{l} A\!\left(\dfrac{2}{3}; -\dfrac{1}{3}\right) \\ A\!\left(-\dfrac{14}{5}; \dfrac{33}{5}\right). \end{array}\right.$$

Vậy: $C(0; -5)$ và $A\!\left(\dfrac{2}{3}; -\dfrac{1}{3}\right)$ hoặc $A\!\left(-\dfrac{14}{5}; \dfrac{33}{5}\right)$. Bài toán có hai nghiệm hình.

**Theo các bạn thì bạn Hùng giải đúng hay sai?**

*ĐÀO CHÍ THANH (GV THPT chuyên Vĩnh Phúc)*
