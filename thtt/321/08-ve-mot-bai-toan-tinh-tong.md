---
layout: thtt_article
title: "Về một bài toán tính tổng"
slug: "08-ve-mot-bai-toan-tinh-tong"
section: "Chuẩn bị thi vào Đại học"
author: "Trần Mạnh Hưng (GV CĐSP Tp. Hồ Chí Minh)"
issue: 321
month: "03"
year: 2004
magazine_pages: "7"
pages: "7"
lang: vi
permalink: /thtt/321/08-ve-mot-bai-toan-tinh-tong/
---

Đề thi tuyển sinh Đại học năm 2003, môn Toán khối B (câu V) có bài toán:

*Cho $n$ là số nguyên dương. Tính tổng:*
$$A = C_n^0 + \frac{2^2 - 1}{2} C_n^1 + \frac{2^3 - 1}{3} C_n^2 + \dots + \frac{2^{n+1} - 1}{n+1} C_n^n.$$

Bài này đã được giải như sau (theo đáp án của Bộ GD và ĐT). Trước hết khai triển:
$$(1 + x)^n = C_n^0 + C_n^1 x + C_n^2 x^2 + \dots + C_n^n x^n$$
Sau đó lấy tích phân hai vế trên $[1, 2]$ được:
$$\left. \frac{1}{n+1}(1 + x)^{n+1} \right|_1^2 = \left. \left(C_n^0 x + C_n^1 \frac{x^2}{2} + \dots + C_n^n \frac{x^{n+1}}{n+1}\right) \right|_1^2$$
$$\Rightarrow C_n^0 + C_n^1\left(\frac{2^2 - 1}{2}\right) + \dots + C_n^n\left(\frac{2^{n+1} - 1}{n+1}\right) = \frac{3^{n+1} - 2^{n+1}}{n+1}.$$

Cách giải này cũng tương tự cách giải câu IVa, đề 86 trong quyển *Bộ đề thi tuyển sinh vào các trường Đại học, Cao đẳng và Trung học chuyên nghiệp* trước đây. Sau đây xin nêu một cách giải khác cho bài toán trên, sử dụng công thức $\left(\dfrac{n+1}{k+1}\right) \cdot C_n^k = C_{n+1}^{k+1}$ (trong đó $n$ là số nguyên dương, $k$ là số nguyên không âm, $k \le n$).

$$\begin{aligned}
A &= \frac{1}{n+1}\left[(n+1)C_n^0 + (2^2 - 1)\frac{(n+1)C_n^1}{2} + \dots + (2^{n+1} - 1)\frac{(n+1)C_n^n}{n+1}\right] \\
&= \frac{1}{n+1}\left[(2 - 1)C_{n+1}^1 + (2^2 - 1)C_{n+1}^2 + \dots + (2^{n+1} - 1)C_{n+1}^{n+1}\right] \\
&= \frac{1}{n+1}\left[2 C_{n+1}^1 + 2^2 C_{n+1}^2 + \dots + 2^{n+1} C_{n+1}^{n+1} - \left(C_{n+1}^1 + C_{n+1}^2 + \dots + C_{n+1}^{n+1}\right)\right] \\
&= \frac{1}{n+1}\left[(2 + 1)^{n+1} - 1 - (2^{n+1} - 1)\right] = \frac{3^{n+1} - 2^{n+1}}{n+1}.
\end{aligned}$$

Cách giải này có một số ưu điểm sau:

1. Đây là cách tính trực tiếp chỉ dùng kiến thức cơ bản của giải tích tổ hợp, không phải dùng đến các kiến thức về tích phân.
2. Việc nhân và chia tổng $A$ với $n + 1$ do một lẽ tự nhiên là mỗi số hạng trong $A$ có mẫu số là $(k + 1)$, biểu thức $C_n^k$ có mẫu số là: $k! = 1 \cdot 2 \cdots k$ và $(n - k)! = ((n + 1) - (k + 1))!$ nên khi nhân mỗi số hạng trong tổng $A$ với $n + 1$ sẽ xuất hiện biểu thức $C_{n+1}^{k+1}$. Đây là suy nghĩ thường gặp trong quá trình tìm lời giải bài toán.
3. Đề thi hiện nay có mục tiêu là phân loại học sinh, phát huy tính sáng tạo, không rập khuôn, không theo lối mòn trong khi giải toán. Cách giải trên phần nào đáp ứng được mục tiêu đó. Hơn nữa từ cách giải trên cũng có thể đề ra các bài toán khác, chẳng hạn:
   - 1. Tính tổng:
     $$(a - 1)C_n^0 + \frac{a^2 - 1}{2}C_n^1 + \frac{a^3 - 1}{3}C_n^2 + \dots + \frac{a^{n+1} - 1}{n+1}C_n^n$$
   - 2. Tính:
     $$(a - b)C_n^0 + \frac{a^2 - b^2}{2}C_n^1 + \frac{a^3 - b^3}{3}C_n^2 + \dots + \frac{a^{n+1} - b^{n+1}}{n+1}C_n^n.$$
