---
layout: thtt_article
title: "Dãy truy hồi trên máy tính cầm tay"
slug: "12-day-truy-hoi-tren-may-tinh-cam-tay"
section: "Diễn đàn dạy học Toán"
author: "Tạ Duy Phượng (Viện Toán học)"
issue: 428
month: "02"
year: 2013
magazine_pages: "28–30"
pages: "28–30"
lang: vi
permalink: /thtt/428/12-day-truy-hoi-tren-may-tinh-cam-tay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/photos/header-dien-dan-day-hoc-toan.webp' | relative_url }}" alt="Diễn đàn dạy học Toán">
</figure>

Dãy truy hồi là dạng toán thường gặp trong các kì thi học sinh giỏi *Giải toán trên máy tính cầm tay*. Quy trình bấm phím lặp giúp tính nhanh, chính xác tới 10 chữ số các số hạng của dãy số, đồng thời rèn luyện tư duy thuật toán.

## I. Dãy truy hồi dạng $x_{n+1} = f(x_n)$

**Thí dụ 1.** *Tính các giá trị của $x_n$ biết $x_1 = 1{,}5$ và $x_{n+1} = \dfrac{1}{2}\left(x_n + \dfrac{2}{x_n}\right)$, $n = 1, 2, \dots$* $(*)$

**Quy trình:**
- *Bước 1.* Khai báo $x_1$: bấm `1.5` `=` (giá trị được lưu vào ô nhớ `Ans`).
- *Bước 2.* Khai báo công thức lặp: `(` `Ans` `+` `2` `÷` `Ans` `)` `÷` `2`.
- *Bước 3.* Bấm liên tiếp `=` để thu được $x_2 \approx 1{,}416666667$, $x_3 \approx 1{,}414215686$, $x_4 \approx 1{,}414213562$. Đây chính là công thức Newton–Raphson tính gần đúng $\sqrt{2}$.

## II. Dãy truy hồi dạng $x_{n+2} = f(x_n, x_{n+1})$

### 1. Dãy Fibonacci: $x_{n+2} = x_{n+1} + x_n$, $x_1 = x_2 = 1$

Công thức tổng quát: $x_n = \dfrac{1}{\sqrt{5}}\left[\left(\dfrac{1 + \sqrt{5}}{2}\right)^n - \left(\dfrac{1 - \sqrt{5}}{2}\right)^n\right]$.

*Quy trình:* Lưu $x_2 = 1$ vào ô `A` (`1 SHIFT STO A`), tính $x_3 = x_2 + x_1$ lưu vào `B` (`+ 1 SHIFT STO B`), sau đó luân phiên `+ ALPHA A SHIFT STO A` và `+ ALPHA B SHIFT STO B`. Lặp lại hai dãy phím này tính được 49 số hạng đầu tiên: $1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, \dots, 7778742049$.

### 2. Dãy Lucas: $x_{n+2} = Ax_{n+1} + Bx_n$, $x_1 = a, x_2 = b$

- *Quy trình 1:* Lưu $b$ vào `A`, tính $x_3$ lưu vào `B`, luân phiên `× A + ALPHA A × B SHIFT STO A` và `× A + ALPHA B × B SHIFT STO B`.
- *Quy trình 2 (có biến đếm `M`):* Lưu `0` vào `M`, $a$ vào `A`, $b$ vào `B`, rồi nhập biểu thức ghép ngăn cách bởi `ALPHA :` tăng `M = M + 1` và cập nhật luân phiên `A = A·B + B·A`, `B = A·A + B·B`, bấm `=` liên tiếp.
- *Quy trình 3 (dùng phím `CALC`):* Nhập `A = A×B + B×A : B = A×A + B×B`, bấm `CALC`, nhập giá trị ban đầu $x_2 = b$, $x_1 = a$ rồi bấm `=` lặp lại.

### 3–5. Các dạng mở rộng

- *Dãy Fibonacci tuyến tính bậc ba:* $u_1 = u_2 = 1, u_3 = 2, u_{n+1} = u_n + u_{n-1} + u_{n-2}$ ($n \ge 3$).
- *Dãy Lucas suy rộng không thuần nhất:* $u_1 = a, u_2 = b, u_{n+1} = Au_n + Bu_{n-1} + f(n)$.
- *Dãy Fibonacci bậc hai phi tuyến:* $u_1 = a, u_2 = b, u_{n+1} = u_n^2 + u_{n-1}^2$.

## Bài tập

1. *(Bộ GD-ĐT, 2000, Lớp 9)* Cho $u_1 = 144, u_2 = 233, u_{n+1} = u_n + u_{n-1}$. 1) Lập quy trình bấm phím tính $u_{n+1}$. 2) Tính $u_{12}, u_{37}, u_{38}, u_{39}$. 3) Tính chính xác đến 5 chữ số sau dấu phẩy các tỉ số $\dfrac{u_2}{u_1}, \dfrac{u_3}{u_2}, \dfrac{u_4}{u_3}, \dfrac{u_6}{u_5}$.
2. *(Bộ GD-ĐT, Lớp 9, 2003)* Cho $u_1 = 2, u_2 = 20, u_{n+1} = 2u_n + u_{n-1}$ ($n \ge 2$). 1) Tính $u_3, u_4, u_5, u_6, u_7$. 2) Viết quy trình tính $u_n$. 3) Tính $u_{22}, u_{23}, u_{24}, u_{25}$.
3. *(Bộ GD-ĐT, THCS, 2007)* Cho $u_n = \dfrac{(13 + \sqrt{3})^n - (13 - \sqrt{3})^n}{2\sqrt{3}}$. 1) Tính 8 số hạng đầu. 2) Lập công thức tính $u_{n+2}$ theo $u_{n+1}$ và $u_n$. 3) Lập quy trình bấm phím liên tục tính $u_n$.
4. *(Bộ GD-ĐT, THCS, 2009)* Cho $U_n = \dfrac{(1 + \sqrt{2})^n - (1 - \sqrt{2})^n}{2\sqrt{2}}$. 1) Chứng minh $U_{n+1} = 2U_n + U_{n-1}$ ($\forall n \ge 2$). 2) Lập quy trình bấm phím tính $U_{n+1}$ với $U_1 = 1, U_2 = 2$. 3) Tính từ $U_{11}$ đến $U_{20}$.
5. *(Bộ GD-ĐT, THCS, 2008)* Cho $U_1 = 2, U_2 = 3, U_{n+1} = 3U_n + 2U_{n-1} + 3$ ($n \ge 2$). 1) Lập quy trình bấm phím. 2) Tính $U_3, U_4, U_5, U_{10}, U_{19}$.
6. *(Bộ GD-ĐT, lớp 12 TH Bổ túc, 2011)* Tính tổng 12 số hạng đầu của dãy $a_1 = 5, a_2 = 3, a_{n+2} = 4a_{n+1} + 5a_n$.
7. *(Chọn đội tuyển, Sở GD-ĐT Lâm Đồng, 2004)* Cho $u_1 = u_2 = 7, u_{n+1} = u_n^2 + u_{n-1}^2$. Tính $u_7$.
8. *(Sở GD-ĐT Thừa Thiên - Huế, THCS, 2007)*
   1) Cho $u_n = \dfrac{(6 + 2\sqrt{7})^n - (6 - 2\sqrt{7})^n}{4\sqrt{7}}$. a) Tính $u_1, \dots, u_8$. b) Lập công thức tính $u_{n+1}$ theo $u_n$ và $u_{n-1}$.
   2) Cho $u_1 = 1, v_1 = 2$, $u_{n+1} = 22v_n - 15u_n$, $v_{n+1} = 17v_n - 12u_n$. a) Tính $u_5, u_{10}, u_{15}, u_{18}, u_{19}$ và $v_5, v_{10}, v_{15}, v_{18}, v_{19}$. b) Viết quy trình tính $u_{n+1}, v_{n+1}$ theo $u_n, v_n$.
9. *(Sở GD-ĐT Đồng Nai, lớp 9, 2004–2005)* Cho dãy thỏa mãn $u_n + u_{n+1} = u_{n+2}$ ($\forall n \ge 1$) và $u_2 = 3, u_{50} = 30$. Tính $S = u_1 + u_2 + \dots + u_{48}$.
