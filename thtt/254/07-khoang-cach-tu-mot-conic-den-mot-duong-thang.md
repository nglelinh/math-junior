---
layout: thtt_article
title: "Khoảng cách từ một cônic đến một đường thẳng"
slug: "07-khoang-cach-tu-mot-conic-den-mot-duong-thang"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Trần Văn Minh (TP. Hồ Chí Minh)"
issue: 254
month: "08"
year: 1998
magazine_pages: "14, 16"
pages: "14, 16"
lang: vi
permalink: /thtt/254/07-khoang-cach-tu-mot-conic-den-mot-duong-thang/
---

Bài toán khoảng cách giữa một đường cônic và một đường thẳng là một bài toán thông thường của lớp 12 mà học sinh thường gặp trong các kì thi. Để các bạn học sinh có thể giải các bài toán một cách đầy đủ và chính xác, tôi xin nêu cách đặt vấn đề một cách tổng quát và cách giải chính xác.

## Bài toán 1 (Khoảng cách từ một Elip đến đường thẳng)

Trong mặt phẳng $Oxy$, cho elip $(E)$:
$$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$$
và một đường thẳng $(\Delta): Ax + By + C = 0$ ($A^2 + B^2 = 1$ và $C > 0$).

1. Tìm điều kiện để $(\Delta)$ và $(E)$ không có điểm chung.
2. Giả sử $M \in (E)$; $MH$ là khoảng cách từ $M$ đến $(\Delta)$. Tìm tọa độ của điểm $M$ sao cho $MH$ ngắn nhất? $MH$ dài nhất? (trong điều kiện $(\Delta) \cap (E) = \varnothing$).

**Giải.**

1. Bạn đọc tự chứng minh được kết quả sau đây bằng phương pháp thông thường:
   $$(\Delta) \cap (E) = \varnothing \iff a^2 A^2 + b^2 B^2 < C^2.$$
2. Giả sử $M(x, y) \in (E)$. Suy ra khoảng cách từ $M$ đến $(\Delta)$:
   $$d = MH = |Ax + By + C|.$$
   Áp dụng bất đẳng thức tam giác, suy ra:
   $$|C - |Ax + By|| \le d \le |Ax + By| + C \quad (1).$$
   Áp dụng bất đẳng thức Schwarz đối với $\dfrac{x}{a},\; \dfrac{y}{b}$ và $aA,\; bB$ ta có:
   $$|Ax + By| \le \sqrt{a^2 A^2 + b^2 B^2} \quad (2).$$
   Từ $(1)$ và $(2)$ suy ra:
   $$0 \le C - \sqrt{a^2 A^2 + b^2 B^2} \le d \le \sqrt{a^2 A^2 + b^2 B^2} + C \quad (3).$$
   Dấu "$=$" ở $(3)$ xảy ra khi và chỉ khi:
   $$\begin{cases} \dfrac{b}{a}Bx = \dfrac{a}{b}Ay \\ \dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1. \end{cases}$$
   Giải hệ này ta có $2$ nghiệm:
   $$\begin{cases} x_1 = \dfrac{a^2 A}{\sqrt{a^2 A^2 + b^2 B^2}} \\ y_1 = \dfrac{b^2 B}{\sqrt{a^2 A^2 + b^2 B^2}} \end{cases} \quad \text{và} \quad \begin{cases} x_2 = -\dfrac{a^2 A}{\sqrt{a^2 A^2 + b^2 B^2}} \\ y_2 = -\dfrac{b^2 B}{\sqrt{a^2 A^2 + b^2 B^2}}. \end{cases}$$
   Thử lại với $M_1(x_1, y_1)$ ta có $d = \sqrt{a^2 A^2 + b^2 B^2} + C$. Từ $(3)$ suy ra:
   $$\max d = \sqrt{a^2 A^2 + b^2 B^2} + C.$$
   Tương tự với $M_2(x_2, y_2)$ ta có $d = C - \sqrt{a^2 A^2 + b^2 B^2} \implies \min d = C - \sqrt{a^2 A^2 + b^2 B^2}$.

   Vậy $MH$ ngắn nhất khi $M \equiv M_2(x_2, y_2)$, $MH$ dài nhất khi $M \equiv M_1(x_1, y_1)$.

## Bài toán 2 (Khoảng cách từ một Parabol đến một đường thẳng)

Trong mặt phẳng $Oxy$, cho Parabol $(P): y^2 = 2px$ và đường thẳng $(\Delta): Ax + By + C = 0$ ($A^2 + B^2 = 1$).

1. Tìm điều kiện để $(P) \cap (\Delta) = \varnothing$.
2. Tìm điểm $M \in (P)$ sao cho khoảng cách từ $M$ đến $(\Delta)$ ngắn nhất (trong điều kiện $(\Delta) \cap (P) = \varnothing$).

**Giải.**

1. Bạn đọc có thể chứng minh kết quả sau đây bằng phương pháp thông thường:
   $$(\Delta) \cap (P) = \varnothing \iff \begin{cases} pB^2 - 2AC < 0 \\ A \ne 0. \end{cases}$$
2. Ta có:
   $$MH = |Ax + By + C| = \frac{|A|}{2p}\left|\left(y + \frac{B}{A}p\right)^2 + \frac{2pAC - B^2 p^2}{A^2}\right|$$
   $$\implies MH \ge \frac{|A|}{2p}\cdot\frac{|2pAC - B^2 p^2|}{A^2} = \frac{2AC - pB^2}{2|A|} \quad (1).$$
   Dấu "$=$" ở $(1)$ xảy ra khi và chỉ khi:
   $$\begin{cases} y = -\dfrac{Bp}{A} \\ y^2 = 2px \end{cases} \iff \begin{cases} x = \dfrac{pB^2}{2A^2} \\ y = -\dfrac{B}{A}p. \end{cases}$$
   Vậy $MH$ đạt giá trị nhỏ nhất tại điểm $M\left(\dfrac{pB^2}{2A^2},\; -\dfrac{B}{A}p\right)$.

**Nhận xét.** Bài toán này chỉ có ý nghĩa khi $(\Delta) \cap (P) = \varnothing$ và không đặt ra vấn đề tìm $\max MH$ vì $M$ có thể ra xa vô tận trên $(P)$.

## Bài toán 3 (Bài toán khoảng cách từ Hypebol đến một đường thẳng và bất đẳng thức giả-Schwarz*)

1. Cho bốn số thực $a, b, x, y$ *(bản gốc in nhầm $a, b, c, d$)* sao cho $(a^2 - b^2)(x^2 - y^2) \ge 0$. Ta có bất đẳng thức:
   $$|ax + by| \ge \sqrt{(a^2 - b^2)(x^2 - y^2)} \quad (1).$$
   Dấu "$=$" xảy ra khi và chỉ khi $ay = -bx$. Ta gọi $(1)$ là *bất đẳng thức giả-Schwarz* (*do tác giả đặt tên*).
2. Tìm điều kiện để hypebol $(H): \dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$ và đường thẳng $(\Delta): Ax + By + C = 0$ không có điểm chung ($A^2 + B^2 = 1$ và $C > 0$).
3. Tìm điểm $M$ trên $(H)$ sao cho khoảng cách từ $M$ đến $(\Delta)$ ngắn nhất (trong điều kiện $(\Delta) \cap (H) = \varnothing$).

**Giải.**

1. Bạn đọc chứng minh dễ dàng bằng phép biến đổi thông thường.
2. Tương tự bài toán 1:
   $$(\Delta) \cap (H) = \varnothing \iff a^2 A^2 - b^2 B^2 > C^2.$$
3. Giả sử $M(x, y) \in (H)$. Khoảng cách từ $M$ đến $(\Delta)$ là:
   $$d = MH = |Ax + By + C|.$$
   Theo bất đẳng thức tam giác ta có:
   $$d \ge ||Ax + By| - |C|| = ||Ax + By| - C|.$$
   Áp dụng bất đẳng thức giả-Schwarz với $Aa,\; Bb$ và $\dfrac{x}{a},\; \dfrac{y}{b}$ ta có:
   $$|Ax + By| \ge \sqrt{(a^2 A^2 - b^2 B^2)\left(\frac{x^2}{a^2} - \frac{y^2}{b^2}\right)} = \sqrt{a^2 A^2 - b^2 B^2} \ge C$$
   $$\implies d \ge \sqrt{a^2 A^2 - b^2 B^2} - C \quad (2).$$
   Dấu "$=$" xảy ra ở $(2)$ khi và chỉ khi:
   $$\begin{cases} A\dfrac{a}{b}y = -\dfrac{Bb}{a}x \\ \dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1. \end{cases}$$
   Giải hệ này ta được $2$ nghiệm:
   $$\begin{cases} x_1 = \dfrac{-Aa^2}{\sqrt{a^2 A^2 - b^2 B^2}} \\ y_1 = \dfrac{Bb^2}{\sqrt{a^2 A^2 - b^2 B^2}} \end{cases} \quad \text{và} \quad \begin{cases} x_2 = \dfrac{Aa^2}{\sqrt{a^2 A^2 - b^2 B^2}} \\ y_2 = \dfrac{-Bb^2}{\sqrt{a^2 A^2 - b^2 B^2}}. \end{cases}$$
   Thử lại $2$ nghiệm này ta thấy dấu "$=$" chỉ xảy ra ở $(2)$ khi $M \equiv M_2(x_2, y_2)$ *(lưu ý với $C>0$, $Ax_1 + By_1 = -\sqrt{a^2A^2-b^2B^2}$ nên $d = \sqrt{a^2A^2-b^2B^2} - C$ đạt tại $M_1$; bản gốc in $M \equiv M_2(x_2, y_2)$)*. Vậy $MH$ ngắn nhất khi $M \equiv M_2(x_2, y_2)$.

**Nhận xét.** Bài toán này chỉ có ý nghĩa khi $(\Delta) \cap (H) = \varnothing$ và tương tự bài toán 2, chỉ đặt vấn đề tìm $\min MH$ vì điểm $M$ có thể ra xa vô tận trên $(H)$.
