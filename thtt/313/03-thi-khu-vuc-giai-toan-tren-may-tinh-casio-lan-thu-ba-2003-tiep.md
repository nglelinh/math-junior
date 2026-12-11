---
layout: thtt_article
title: "Thi khu vực giải toán trên máy tính Casio lần thứ ba – 2003 (Tiếp theo số trước)"
slug: "03-thi-khu-vuc-giai-toan-tren-may-tinh-casio-lan-thu-ba-2003-tiep"
section: "Các kì thi toán"
author: "Tạ Duy Phượng (Viện Toán học) – Nguyễn Hữu Thảo (Vụ Trung học Phổ thông)"
issue: 313
month: "07"
year: 2003
magazine_pages: "2–4"
pages: "2–4"
lang: vi
permalink: /thtt/313/03-thi-khu-vuc-giai-toan-tren-may-tinh-casio-lan-thu-ba-2003-tiep/
---

## DẠNG 2. Máy tính bỏ túi – Một công cụ để học toán giỏi và bước đầu tiếp cận với lập trình và công nghệ tin học

Những bài dưới đây được lựa chọn nhằm thể hiện mối quan hệ hữu cơ giữa máy tính (tư duy thuật toán, quy trình thao tác nghiêm ngặt, các bước lập trình,...) và các kiến thức toán học (dãy số, công thức tổng quát của dãy số, phép chia hết,...).

**Bài 8.** *(Đề chính thức)* Cho dãy số $u_1 = 2$, $u_2 = 20$, $u_{n+1} = 2u_n + u_{n-1}$ ($n \ge 2$).
1. Tính $u_3, u_4, u_5, u_6, u_7, u_8$.
2. Viết quy trình bấm phím liên tục để tính giá trị của $u_n$ với $u_1 = 2$, $u_2 = 20$.
3. Sử dụng quy trình trên, tính giá trị của $u_{22}, u_{23}, u_{24}, u_{25}$.

**Giải.**
1. $u_3 = 42$; $u_4 = 104$; $u_5 = 250$; $u_6 = 604$.
2. Trên **Casio fx-500A** hoặc **fx-220**:
   - Bấm phím: `20` `[Min]` `[×]` `2` `[+]` `2` `[=]`
   - Rồi lặp lại dãy phím: `[SHIFT]` `[X↔M]` `[+]` `[MR]` `[×]` `2` `[=]`

   Trên **fx-570MS** hoặc **fx-500MS**:
   - Bấm phím: `20` `[SHIFT]` `[STO]` `[A]` `[×]` `2` `[+]` `2` `[SHIFT]` `[STO]` `[B]`
   - Rồi lặp lại dãy phím: `[×]` `2` `[+]` `[ALPHA]` `[A]` `[SHIFT]` `[STO]` `[A]` ; `[×]` `2` `[+]` `[ALPHA]` `[B]` `[SHIFT]` `[STO]` `[B]`
3. $u_{22} = 804268156$; $u_{23} = 1941675090$; $u_{24} = 4687618336$; $u_{25} = 11316911762$.

**Nhận xét.** Một số thí sinh đã dùng quy trình sau trên **Casio fx-500A**: `2` `[Min]` `20`, lặp lại: `[M+]` `[M+]` `[SHIFT]` `[X↔M]`. Quy trình này đúng (dựa trên phân tích $u_{n+1} = 2u_n + u_{n-1} = u_n + u_n + u_{n-1}$) nhưng khó dùng nếu đề bài tổng quát hơn (thay $u_{n+1} = 2u_n + u_{n-1}$ bằng $u_{n+1} = 10u_n + u_{n-1}$).

Một số thí sinh đã dùng quy trình sau trên **Casio fx-570MS**:
`2` `[SHIFT]` `[STO]` `[A]` `20` `[SHIFT]` `[STO]` `[B]`
Khai báo công thức $u_{n+1} = 2u_n + u_{n-1}$:
`[ALPHA]` `[C]` `[ALPHA]` `[=]` `2` `[ALPHA]` `[B]` `[+]` `[ALPHA]` `[A]` `[ALPHA]` `[:]` `[ALPHA]` `[A]` `[ALPHA]` `[=]` `[ALPHA]` `[B]` `[ALPHA]` `[:]` `[ALPHA]` `[B]` `[ALPHA]` `[=]` `[ALPHA]` `[C]`
Rồi lặp lại dãy phím: `[=]` ... `[=]`.

Quy trình này rất hay nhưng không dùng được trên Casio fx-500MS vì Casio fx-500MS không có phím `[ALPHA]` `[=]`.

**Bài 9.** Cho dãy số:
$$u_n = \frac{(2 + \sqrt{3})^n - (2 - \sqrt{3})^n}{2\sqrt{3}}, \quad n = 0, 1, 2, \dots$$
1. Tính 8 số hạng đầu tiên của dãy này.
2. Lập một công thức truy hồi để tính $u_{n+2}$ theo $u_{n+1}$ và $u_n$.
3. Lập một quy trình tính $u_n$ trên máy Casio fx-500A hoặc Casio fx-570MS.
4. Tìm tất cả các số $n$ nguyên để $u_n$ chia hết cho $3$.

**Giải.**
1. $u_0 = 0$; $u_1 = 1$; $u_2 = 4$; $u_3 = 15$; $u_4 = 56$; $u_5 = 209$; $u_6 = 780$; $u_7 = 2911$.
2. Ta sẽ chứng minh $u_{n+2} = 4u_{n+1} - u_n$. Thật vậy, đặt $a_n = \dfrac{(2 + \sqrt{3})^n}{2\sqrt{3}}$ và $b_n = \dfrac{(2 - \sqrt{3})^n}{2\sqrt{3}}$. Khi ấy, $u_n = a_n - b_n$; $u_{n+1} = (2 + \sqrt{3})a_n - (2 - \sqrt{3})b_n$;
   $$\begin{aligned}
   u_{n+2} &= (2 + \sqrt{3})^2 a_n - (2 - \sqrt{3})^2 b_n \\
   &= (7 + 4\sqrt{3})a_n - (7 - 4\sqrt{3})b_n \\
   &= (8 + 4\sqrt{3})a_n - (8 - 4\sqrt{3})b_n - (a_n - b_n) = 4u_{n+1} - u_n.
   \end{aligned}$$
3. Quy trình trên **Casio fx-500A** hoặc **Casio fx-220**:
   - Bấm: `1` `[Min]` `[×]` `4` `[+]` `0` `[=]`
   - Lặp lại dãy phím: `[SHIFT]` `[X↔M]` `[-]` `[-]` `[(]` `[MR]` `[×]` `4` `[=]`

   Quy trình trên **Casio fx-570MS** hoặc **Casio fx-500MS**:
   - Bấm: `1` `[SHIFT]` `[STO]` `[A]` `[×]` `4` `[-]` `0` `[SHIFT]` `[STO]` `[B]`
   - Lặp lại dãy phím: `[×]` `4` `[-]` `[ALPHA]` `[A]` `[SHIFT]` `[STO]` `[A]` ; `[×]` `4` `[-]` `[ALPHA]` `[B]` `[SHIFT]` `[STO]` `[B]`
4. $u_n$ chia hết cho $3$ khi và chỉ khi $n$ chia hết cho $3$.

   *Chứng minh:* Vì $u_{n+2} = 3u_{n+1} + (u_{n+1} - u_n)$ nên $u_{n+2} \equiv u_{n+1} - u_n \pmod 3$.
   Phần dư của 8 số hạng đầu khi chia cho $3$ là $0; 1; 1; 0; 2; 2; 0; 1$ nên $u_6 \equiv u_0$; $u_7 \equiv u_1$ và $u_{n+6} \equiv u_n \pmod 3$. Vì $u_0; u_3; u_6$ chia hết cho $3$ nên $u_n$ chia hết cho $3$ khi và chỉ khi $n$ chia hết cho $3$.

**Bài 10.** Cho $u_0 = 2$, $u_1 = 10$ và $u_{n+1} = 10u_n - u_{n-1}$, $n = 1, 2, \dots$
1. Lập một quy trình tính $u_{n+1}$.
2. Tìm công thức tổng quát của $u_n$.
3. Tính $u_2, u_3, u_4, u_5, u_6$.

**Giải.**
1. Quy trình trên **Casio fx-500A** hoặc **fx-220**:
   - Bấm: `10` `[Min]` `[×]` `10` `[-]` `2` `[=]`
   - Lặp lại dãy phím: `[SHIFT]` `[X↔M]` `[-]` `[-]` `[(]` `[MR]` `[×]` `10` `[=]`

   Quy trình trên **Casio fx-570MS** hoặc **Casio fx-500MS**:
   - Bấm: `10` `[SHIFT]` `[STO]` `[A]` `[×]` `10` `[-]` `2` `[SHIFT]` `[STO]` `[B]`
   - Lặp lại dãy phím: `[×]` `10` `[-]` `[ALPHA]` `[A]` `[SHIFT]` `[STO]` `[A]` ; `[×]` `10` `[-]` `[ALPHA]` `[B]` `[SHIFT]` `[STO]` `[B]`
2. Công thức tổng quát của $u_n$ là: $u_n = (5 + 2\sqrt{6})^n + (5 - 2\sqrt{6})^n$.

   *Chứng minh (theo quy nạp):*
   $$\begin{aligned}
   u_{n+1} &= 10u_n - u_{n-1} \\
   &= 10\left[(5 + 2\sqrt{6})^n + (5 - 2\sqrt{6})^n\right] - \left[(5 + 2\sqrt{6})^{n-1} + (5 - 2\sqrt{6})^{n-1}\right] \\
   &= (5 + 2\sqrt{6})^n \left(10 - \frac{1}{5 + 2\sqrt{6}}\right) + (5 - 2\sqrt{6})^n \left(10 - \frac{1}{5 - 2\sqrt{6}}\right) \\
   &= (5 + 2\sqrt{6})^{n+1} + (5 - 2\sqrt{6})^{n+1}.
   \end{aligned}$$
3. $u_2 = 98$; $u_3 = 970$; $u_4 = 9602$; $u_5 = 95050$; $u_6 = 940898$.

**Bài 11.** Cho dãy số:
$$u_n = \left(\frac{3 + \sqrt{5}}{2}\right)^n + \left(\frac{3 - \sqrt{5}}{2}\right)^n - 2, \quad n = 1, 2, \dots$$
1. Tính 5 số hạng đầu tiên của dãy số.
2. Lập một công thức truy hồi để tính $u_{n+1}$ theo $u_n$ và $u_{n-1}$.
3. Lập một quy trình tính $u_{n+1}$.
4. Chứng minh rằng $u_n = 5m^2$ khi $n$ chẵn và $u_n = m^2$ khi $n$ lẻ.

**Bài 12.** *(Đề chính thức)*
1. Viết kết quả của các biểu thức sau dưới dạng phân số:
   $$A = \cfrac{20}{2 + \cfrac{1}{3 + \cfrac{1}{4 + \cfrac{1}{5}}}}; \qquad B = \cfrac{2}{5 + \cfrac{1}{6 + \cfrac{1}{7 + \cfrac{1}{8}}}}; \qquad C = \cfrac{2003}{2 + \cfrac{3}{4 + \cfrac{5}{6 + \cfrac{7}{8}}}}.$$
2. Tìm các số tự nhiên $a$ và $b$ biết:
   $$\frac{329}{1051} = \cfrac{1}{3 + \cfrac{1}{5 + \cfrac{1}{a + \cfrac{1}{b}}}}.$$

**Bài 13.** Thời gian mà quả đất quay một vòng quanh mặt trời được viết dưới dạng:
$$365 + \cfrac{1}{4 + \cfrac{1}{7 + \cfrac{1}{3 + \cfrac{1}{5 + \cfrac{1}{20}}}}}.$$
Dựa vào liên phân số này, người ta có thể tìm ra số năm nhuận. Thí dụ, dùng liên phân số $365 + \dfrac{1}{4}$ thì cứ 4 năm lại có 1 năm nhuận, còn nếu dùng liên phân số $365 + \cfrac{1}{4 + \cfrac{1}{7}} = 365\dfrac{7}{29}$ thì cứ 29 năm sẽ có 7 năm nhuận.
1. Hãy tính giá trị (dưới dạng phân số) của các liên phân số sau:
   a) $365 + \cfrac{1}{4 + \cfrac{1}{7 + \cfrac{1}{3}}}$; \quad b) $365 + \cfrac{1}{4 + \cfrac{1}{7 + \cfrac{1}{3 + \cfrac{1}{5}}}}$; \quad c) Liên phân số ở đề bài.
2. Kết luận về số năm nhuận dựa theo các phân số nhận được.

**Nhận xét:** Các đề thi trên phần nào cho thấy khả năng sử dụng tích cực máy tính trong học toán (không chỉ trong làm tính).
