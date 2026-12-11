---
layout: thtt_article
title: "Cung đàn và cấp số nhân"
slug: "12-cung-dan-va-cap-so-nhan"
section: "Toán học và đời sống"
author: "Trịnh An Ninh (Hà Nội)"
issue: 258
month: "12"
year: 1998
magazine_pages: "24, 20"
pages: "24, 20"
lang: vi
permalink: /thtt/258/12-cung-dan-va-cap-so-nhan/
---

Với người biết nghe âm nhạc, thì có lẽ ở trên đời này không có sự bực mình nào bằng phải nghe tiếng đàn sai giọng, mà từ chuyên môn gọi là "phô". Đàn "phô" có nhiều nguyên nhân, mà nguyên nhân chính là sự phân chia phím đàn trên cần đàn không đúng cách. Ta hãy tìm hiểu chính xác vấn đề này.

## 1. Từ góc độ Vật lí

Nhạc âm là do sự dao động tuần hoàn của dây đàn, tạo thành sóng truyền qua không khí đến tai. Tần số dao động càng nhỏ thì âm càng trầm (thấp); tần số dao động càng lớn thì âm càng bổng (cao). Với nhạc âm, âm thanh lên một "quãng $8$" thì tần số tăng gấp đôi.

Chẳng hạn âm **LA trầm** có tần số $108\,\text{Hz}$ thì âm **LA trung** có tần số $216\,\text{Hz}$, âm **LA bổng** có tần số $432\,\text{Hz}$.

Độ cao của âm thanh (tần số) phụ thuộc vào độ căng và chiều dài của dây. Cùng một độ căng mà chiều dài của dây giảm đi một nửa thì tần số dao động tăng gấp đôi và âm thanh lên một "quãng $8$". Ví dụ gảy nốt LA trầm khi dây buông thì gảy nốt LA trung khi bấm ở phím $12$ là chính giữa dây đàn (tính từ phím đồng ở cổ đàn đến phím đồng trên ngựa đàn). Vẫn trên dây ấy muốn có nốt LA bổng thì phải bấm chính giữa đoạn dây còn lại… (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/258/figures/fig-12-hinh-1.svg' | relative_url }}" alt="Hình 1: Minh họa đàn ghi-ta với sự chia dây đàn theo các quãng 8: 1/2, 1/4, 1/8, 1/16">
  <figcaption>Hình 1 — Chia dây đàn ghi-ta theo các quãng $8$.</figcaption>
</figure>

## 2. Đến góc độ Toán học

a) Trên cần đàn, độ dài các "quãng $8$" tạo nên một cấp số nhân lùi vô hạn có công bội $q = \dfrac{1}{2}$ với số hạng đầu tiên là $u_1 = \dfrac{1}{2}$, đó là:
$$\div\!\!\div\ \frac{1}{2};\ \frac{1}{4};\ \frac{1}{8};\ \frac{1}{16};\ \dots$$

b) Trong mỗi "quãng $8$" lại phải chia phím theo $7$ nốt nhạc. Lấy giọng Đô trưởng làm chuẩn thì ta có:

| Nốt nhạc | Đồ | rê | mi | fa | son | la | si | đô |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Số bán cung sang nốt kế | $2$ | $2$ | $1$ | $2$ | $2$ | $2$ | $1$ | |

Các số ở dưới nốt nhạc chỉ $1$ hoặc $2$ bán cung. Do luật âm thanh các quãng nốt gồm $2$ bán cung, riêng hai quãng *(mi–fa)* và *(si–đô)* chỉ có một bán cung nên tất cả chỉ có $12$ bán cung. Trên cần đàn, mỗi bán cung được chia bởi một phím bằng đồng, *khoảng cách các phím cứ nhỏ dần theo luật của cấp số nhân lùi mà công thức là $u_n = u_1 q^{n-1}$ với $q < 1$*.

Vẽ cần đàn với vài "quãng $8$" (xem Hình 2) ta thấy:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/258/figures/fig-12-hinh-2.svg' | relative_url }}" alt="Hình 2: Sơ đồ cần đàn với quãng 8 đầu S1 gồm u1..u12 và quãng 8 sau S2 gồm u13..u24">
  <figcaption>Hình 2 — Phân bố khoảng cách các phím trên cần đàn theo cấp số nhân lùi.</figcaption>
</figure>

Gọi $S_1$ là độ dài "quãng $8$" thứ $1$, $S_2$ là độ dài "quãng $8$" thứ $2$ thì:
$$\begin{aligned}
S_1 &= u_1 + u_2 + \dots + u_{12} = u_1 + u_1 q + u_1 q^2 + \dots + u_1 q^{11} = u_1(1 + q + q^2 + \dots + q^{11}), \\
S_2 &= u_{13} + u_{14} + \dots + u_{24} = u_1 q^{12} + u_1 q^{13} + \dots + u_1 q^{23} = u_1 q^{12}(1 + q + q^2 + \dots + q^{11}).
\end{aligned}$$

Như trên ta đã biết, $S_1 = 2S_2$ nên:
$$u_1(1 + q + q^2 + \dots + q^{11}) = 2u_1 q^{12}(1 + q + q^2 + \dots + q^{11})$$
$$\Rightarrow 2q^{12} = 1 \Rightarrow q = 0{,}5^{\frac{1}{12}} \Rightarrow \log q = \frac{1}{12}\lg 0{,}5 \Rightarrow q \approx 0{,}9439.$$

Công bội $q$ này là chung cho tất cả các loại đàn dây bấm. Chiều dài dây buông chỉ phụ thuộc vào khoảng cách phím bán cung đầu tiên, bởi mỗi bán cung có khoảng cách (số gần đúng) là một số hạng của cấp số nhân lùi vô hạn có số hạng tổng quát là:
$$u_n = u_1 \cdot 0{,}9439^{n-1}.$$

Gọi $S$ là chiều dài dây buông thì $S$ là tổng của khoảng cách tất cả các phím hay là tổng của tất cả các số hạng của cấp số nhân lùi vô hạn, với công thức:
$$S = \frac{u_1}{1 - q} \approx \frac{u_1}{1 - 0{,}9439} = \frac{u_1}{0{,}0561}.$$

Dưới đây là bảng tính cho khoảng cách phím và độ dài dây buông của đàn ghi-ta (ví dụ trên dây mí, đơn vị là milimét):

| Phím đầu (Fa) | Phím 2 (Fa#) | Phím 3 (Son) | … | Độ dài cần đàn đến phím 12 (Mi) | … | Độ dài dây buông |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $30{,}0$ | $28{,}3$ | $26{,}7$ | … | $267{,}3$ | … | $534{,}7$ |
| $34{,}0$ | $32{,}2$ | $30{,}3$ | … | $303{,}1$ | … | $606{,}2$ |
| $35{,}0$ | $33{,}0$ | $31{,}2$ | … | $312{,}0$ | … | $623{,}9$ |

Các bạn thấy đấy: toán học cần thiết và giúp ích cho người chơi đàn và cả người sản xuất đàn.
