---
layout: thtt_article
title: "Sai lầm ở đâu: Giải đáp «Lời giải một bài toán hình học không gian» & Tại sao bạn Nam lại cười?"
slug: "12-sai-lam-o-dau"
section: "Sai lầm ở đâu"
author: "Quang Phúc, Đậu Thanh Kỳ"
issue: 426
month: "12"
year: 2012
magazine_pages: "30"
pages: "30"
lang: vi
permalink: /thtt/426/12-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/photos/header-sailamodau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp bài: Lời giải một bài toán hình học không gian
*(Đề đăng trên THTT số 423, tháng 9 năm 2012)*

Lời giải của bạn *Nam* đã phạm sai lầm khi nhận xét $MO$ nhỏ nhất khi và chỉ khi $MO \perp (ABCD)$ (!).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/figures/fig-12-sai-lam.svg' | relative_url }}" alt="Hình vẽ minh họa Giải đáp Sai lầm ở đâu">
</figure>

Nhận xét rằng $O, M$ và $SC$ cùng nằm trong mặt phẳng $(SAC)$ có $O, SC$ cố định, $M$ là điểm chuyển động trên đoạn $SC$. Từ đó suy ra $MO$ nhỏ nhất khi và chỉ khi $M$ là hình chiếu của $O$ trên $SC$, hay $MO$ vuông góc với $SC$ tại $M$.

*Ta có thể giải lại bài toán đó như sau:*

Gọi $O$ là giao điểm của $AC$ và $BD$, khi đó $CO = \dfrac{a\sqrt{2}}{2}$. Ta có $BD \perp AC$, $SA \perp (ABCD) \Rightarrow SA \perp BD$. Từ đó $BD \perp (SAC)$, mà $MO \subset (SAC)$ nên $BD \perp MO$. Ta thấy $S_{MBD} = \dfrac{1}{2}BD \cdot MO$, suy ra diện tích tam giác $MBD$ nhỏ nhất khi và chỉ khi $M$ là hình chiếu vuông góc của điểm $O$ trên $SC$, lúc đó tam giác $COM$ vuông tại $M$.

Ta có $SC^2 = SA^2 + AC^2 = 4a^2 \Rightarrow SC = 2a$. Do $\triangle COM \sim \triangle CSA$ nên

$$\frac{CM}{CA} = \frac{CO}{CS} \implies CM = \frac{CO \cdot CA}{CS} = \frac{a}{2}.$$

Vậy $S_{MBD}$ nhỏ nhất khi $M$ thuộc cạnh $SC$ sao cho $CM = \dfrac{a}{2}$, hay $\dfrac{CM}{CS} = \dfrac{1}{4}$.

*Nhận xét.* Các bạn có lời bình và đáp án tốt: *Lê Văn Thắng*, *Trần Trí Dũng* (Thái Bình); *Phan Xuân Đức* (Nghệ An); *Dương Minh Chí* (Đồng Tháp); *Đặng Phi Phôn*, *Phạm Quốc Đạt* (Bà Rịa – Vũng Tàu); *Võ Thị Thiên Trang* (Bình Định).

*QUANG PHÚC*

## Tại sao bạn Nam lại cười?

*Nam đố Bình bài toán:* Giải phương trình

$$5 \cdot 2^x - 7 = \frac{x + 2}{2x - 1}. \tag{1}$$

*Bình đã đưa ra lời giải như sau:*

Điều kiện $x \ne \dfrac{1}{2}$. Xét hai hàm số $f(x) = 5 \cdot 2^x - 7$ và $g(x) = \dfrac{x + 2}{2x - 1}$ trên tập $D = \mathbb{R} \setminus \left\{\dfrac{1}{2}\right\}$.

Ta có $f'(x) = 5 \cdot 2^x \ln 2 > 0$; $g'(x) = -\dfrac{5}{(2x - 1)^2} < 0$, với $\forall x \in D$.

Suy ra hàm số $f(x)$ đồng biến trên $D$, hàm số $g(x)$ nghịch biến trên $D$.

Do đó PT $f(x) = g(x)$ có không quá một nghiệm. Dễ thấy $x = 1$ là một nghiệm của PT (1). Vậy PT có nghiệm duy nhất $x = 1$.

*Nam tủm tỉm cười. Vì sao thế các bạn nhỉ?*

*ĐẬU THANH KỲ (GV THPT Diễn Châu IV, Nghệ An)*
