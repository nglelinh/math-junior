---
layout: thtt_article
title: "Sai lầm ở đâu?: Giá trị nhỏ nhất của F – Đúng hay sai?"
slug: 14-sai-lam-o-dau-gia-tri-nho-nhat-cua-f
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)"
issue: 490
month: "04"
year: 2018
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/490/14-sai-lam-o-dau-gia-tri-nho-nhat-cua-f/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/photos/header-sai-lam.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: ĐÃ LÀ GIÁ TRỊ LỚN NHẤT CHƯA?

*(Đề đăng trên TH&TT số 486, tháng 12 năm 2017 — Kihivi)*

**Phân tích sai lầm.** Lời giải đã mắc sai lầm ngay bước đầu khi so sánh $BD = \dfrac{AC \cdot BC}{AE}$ với đại lượng biến thiên $\dfrac{(AC + BC)^2}{4AE}$ mà không phải với một hằng số.

**Lời giải đúng.** Vẽ đường kính $AE$, ta có $\triangle BDC \sim \triangle ACE$ (g.g) $\Rightarrow \dfrac{BD}{AC} = \dfrac{BC}{AE} \Rightarrow DB^2 = \dfrac{AC^2 \cdot BC^2}{AE^2}$ (1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-14-01.svg' | relative_url }}" alt="Hình minh họa giải đáp Sai lầm ở đâu">
</figure>

Gọi $H = AE \cap BC$. Trong $\triangle ACE$ vuông tại $C$ có đường cao $CH$:
$$AC^2 = AH \cdot AE, \qquad BC^2 = 4HC^2 = 4AH \cdot HE.$$
Thay vào (1):
$$DB^2 = \frac{4AH^2 \cdot (AE - AH)}{AE} = \frac{1}{R} AH \cdot AH \cdot (4R - 2AH) \le \frac{1}{R}\left(\frac{AH + AH + 4R - 2AH}{3}\right)^3 = \frac{64R^2}{27}.$$
Vậy giá trị lớn nhất của đường cao $BD$ là $\dfrac{8\sqrt{3}\,R}{9}$ khi $AH = \dfrac{4}{3}R$.

## ĐỀ KỲ NÀY: GIÁ TRỊ NHỎ NHẤT CỦA $F$ – ĐÚNG HAY SAI?

*(Nguyễn Văn Xá, GV THPT Yên Phong số 2, Bắc Ninh)*

**Bài toán.** Cho hai số thực $x, y$ thỏa mãn:
$$\begin{cases} x^3 - 3y = 1 + 3y^2 \\ y^3 + 3x^2 = 3x - 1. \end{cases}$$
Tính giá trị nhỏ nhất của biểu thức $F = 2x^2 - y^2$.

**Lời giải của bạn Dương:**
Ta có $\begin{cases} x^3 = 3y^2 + 3y + 1 \\ -3x^2 + 3x - 1 = y^3 \end{cases} \Rightarrow x^3 - 3x^2 + 3x - 1 = y^3 + 3y^2 + 3y + 1 \Leftrightarrow (x - 1)^3 = (y + 1)^3 \Leftrightarrow y = x - 2$.
Do đó:
$$F = 2x^2 - (x - 2)^2 = x^2 + 4x - 4 = (x + 2)^2 - 8 \ge -8.$$
Đẳng thức $F = -8$ xảy ra khi $x = -2 \Rightarrow y = -4$. Vậy $\min F = -8$.

*Theo bạn kết quả của bạn Dương đúng hay sai?*
