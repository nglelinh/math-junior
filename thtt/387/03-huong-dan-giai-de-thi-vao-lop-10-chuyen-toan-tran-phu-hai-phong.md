---
layout: thtt_article
title: "Hướng dẫn giải đề thi vào lớp 10 chuyên Toán Trường THPT chuyên Trần Phú, Hải Phòng năm học 2009–2010"
slug: "03-huong-dan-giai-de-thi-vao-lop-10-chuyen-toan-tran-phu-hai-phong"
section: "Đề thi vào lớp 10"
author: "Đoàn Thái Sơn (GV THPT chuyên Trần Phú, Hải Phòng) giới thiệu"
issue: 387
month: "09"
year: 2009
magazine_pages: "5"
pages: "5"
lang: vi
permalink: /thtt/387/03-huong-dan-giai-de-thi-vao-lop-10-chuyen-toan-tran-phu-hai-phong/
---

*(Đề thi đã đăng trên THTT số 386, tháng 8 năm 2009)*

**Bài 1.** Để ý rằng $4 + 2\sqrt{3} = (\sqrt{3} + 1)^2$ và $17\sqrt{5} - 38 = (\sqrt{5} - 2)^3$ nên $x = -1$. Do đó $P = 1$.

**Bài 2.** Theo định lí Viète ta có

$$x_1 + x_2 = -b; \quad x_1 x_2 = c \qquad (3)$$

$$(x_1 + 1) + (x_2 + 1) = b^2; \quad (x_1 + 1)(x_2 + 1) = bc \qquad (4)$$

Thay $(3)$ vào $(4)$ ta có

$$b^2 + b - 2 = 0 \iff b = 1 \text{ hoặc } b = -2;$$

và

$$c - b + 1 = bc. \qquad (5)$$

*Đáp số:* $b = 1$, $c \le \dfrac{1}{4}$ hoặc $b = -2$, $c = -1$.

**Bài 3.** 2) Do $ab + bc + ca \le \dfrac{(a + b + c)^2}{3} \le 3$ nên

$$\frac{2007}{ab + bc + ca} \ge 669.$$

Mặt khác, sử dụng BĐT phần 1) ta có

$$\left(\frac{1}{a^2 + b^2 + c^2} + \frac{1}{ab + bc + ca} + \frac{1}{ab + bc + ca}\right)(a^2 + b^2 + c^2 + 2ab + 2bc + 2ca) \ge 9.$$

Suy ra

$$\frac{1}{a^2 + b^2 + c^2} + \frac{2}{ab + bc + ca} \ge \frac{9}{(a + b + c)^2} \ge 1.$$

Vậy

$$\frac{1}{a^2 + b^2 + c^2} + \frac{2009}{ab + bc + ca} \ge 670.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

**Bài 4.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/03-hinh-1.svg' | relative_url }}" alt="Hình minh họa Bài 4 — Đề thi vào lớp 10 chuyên Toán THPT chuyên Trần Phú, Hải Phòng">
  <figcaption>Hình minh họa Bài 4</figcaption>
</figure>

1) Chứng tỏ $\widehat{BOP} = \widehat{PNC} = \dfrac{1}{2}(\widehat{BAC} + \widehat{ABC})$ để suy ra tứ giác $BOPN$ nội tiếp. Chứng minh tứ giác $AOQM$ nội tiếp hoàn toàn tương tự. Chỉ ra $\widehat{AQB} = \widehat{APB} = 90^\circ$, để suy ra tứ giác $AQPB$ nội tiếp.

2) Tam giác $AQB$ vuông tại $Q$ có $QE$ là trung tuyến và $\widehat{ABO} = \widehat{OBC}$ nên $QE \parallel BC$. Lại có $EF \parallel BC$. Vậy ba điểm $Q, E, F$ thẳng hàng.

3) Từ $\triangle MOP \sim \triangle COB$; $\triangle NOQ \sim \triangle COA$; $\triangle POQ \sim \triangle BOA$ suy ra

$$\frac{OM}{OC} = \frac{MP}{a} = \frac{NQ}{b} = \frac{PQ}{c} = \frac{MP + NQ + PQ}{a + b + c}.$$

**Bài 5.**

1) Ta có $3^x = (y + 1)(y^2 - y + 1)$. Suy ra tồn tại $m, n \in \mathbb{N}$ sao cho

$$\begin{cases} y + 1 = 3^m \\ y^2 - y + 1 = 3^n \\ m + n = x \end{cases} \iff \begin{cases} y = 3^m - 1 \\ 9^m - 3 \cdot 3^m + 3 = 3^n \\ m + n = x. \end{cases}$$

- Nếu $m = 0$ thì $y = 0$ suy ra $x = 0$.
- Nếu $m > 0$ thì $3^n \;\vdots\; 3$ và $3^n \;\not\vdots\; 9$ nên $n = 1$; $m = 1$. Tìm được $x = 2, y = 2$.

*Đáp số:* $(x; y) = (0; 0); (2; 2)$.

2) Ta tô các ô vuông của bảng bởi hai màu đen trắng xen kẽ như bàn cờ vua. Lúc đầu tổng số sỏi ở các ô đen bằng $1005 \times 2009$ là một số lẻ. Sau mỗi phép thực hiện thao tác $T$, tổng số sỏi ở các ô đen không thay đổi tính chẵn lẻ, nên sau mỗi thao tác tổng số sỏi ở các ô đen luôn là một số lẻ. Vậy, không thể chuyển tất cả viên sỏi trên bảng ô vuông về cùng một ô sau một số hữu hạn phép thực hiện thao tác $T$.
