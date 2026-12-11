---
layout: thtt_article
title: "Một dạng bất đẳng thức về tổng các lũy thừa"
slug: "04-mot-dang-bat-dang-thuc-ve-tong-cac-luy-thua"
section: "Chuẩn bị thi vào đại học"
author: "Đỗ Bá Chủ (GV THPT Đông Hưng Hà – Thái Bình)"
issue: 288
month: "06"
year: 2001
magazine_pages: "5, 7"
pages: "5, 7"
lang: vi
permalink: /thtt/288/04-mot-dang-bat-dang-thuc-ve-tong-cac-luy-thua/
---

*"Tìm được lời giải cho một bài toán là một phát minh"* (Pôlya). Sẽ thông minh hơn nếu ta biết vận dụng nó để sáng tạo, tìm lời giải cho các bài toán mới. Bài T7/282 là một thí dụ minh họa ý tưởng trên (xem lời giải ở THTT số 286 (4/2001)). Từ kết quả của bài toán này ta có bài toán sau:

**Bài toán.** Cho các số nguyên dương $k, n$ và các số thực không âm $a_1, a_2, \dots, a_k$ thỏa mãn $a_1 + a_2 + \dots + a_k \ge k$. Chứng minh rằng:
$$a_1^{n+1} + a_2^{n+1} + \dots + a_k^{n+1} \ge a_1^n + a_2^n + \dots + a_k^n. \qquad (*)$$
$(*)$ trở thành đẳng thức $\iff a_1 = a_2 = \dots = a_k = 1$.

Vận dụng BĐT $(*)$ giúp ta giải được nhiều bài toán khác.

**Bài toán 1.** *(ĐHQG Hà Nội Khối A – 2000).* Với $a, b, c$ là ba số thực bất kì thỏa mãn điều kiện $a + b + c = 0$. Chứng minh rằng:
$$8^a + 8^b + 8^c \ge 2^a + 2^b + 2^c. \qquad (1)$$

Bài toán trên có nhiều cách giải (THTT số 278 (8/2000) và số 281 (11/2000) hoặc *Giới thiệu các đề thi môn toán – 2000*). Sau đây là một cách giải có áp dụng BĐT $(*)$.

Cố nhiên: $2^a, 2^b, 2^c > 0\;\forall a, b, c$ và $2^a + 2^b + 2^c \ge 3\sqrt[3]{2^{a+b+c}} = 3$ (BĐT Cauchy). Từ đó áp dụng BĐT $(*)$ ta có:
$$8^a + 8^b + 8^c = (2^a)^3 + (2^b)^3 + (2^c)^3 \ge (2^a)^2 + (2^b)^2 + (2^c)^2 \ge 2^a + 2^b + 2^c.$$
Suy ra $8^a + 8^b + 8^c \ge 2^a + 2^b + 2^c$ (đpcm). Đẳng thức xảy ra $\iff 2^a = 2^b = 2^c = 1 \iff a = b = c = 0$.

**Bài toán 2.** Cho các số nguyên dương $k, n$ và các số thực khác không $x_1, x_2, \dots, x_n$. Chứng minh rằng:
$$\left(\frac{x_1}{x_2}\right)^{2k} + \left(\frac{x_2}{x_3}\right)^{2k} + \dots + \left(\frac{x_n}{x_1}\right)^{2k} \ge \frac{x_1}{x_2} + \frac{x_2}{x_3} + \dots + \frac{x_n}{x_1}. \qquad (2)$$

*Giải.* Áp dụng liên tiếp BĐT $(*)$ ta có:
$$\begin{aligned}
\left(\frac{x_1}{x_2}\right)^{2k} + \left(\frac{x_2}{x_3}\right)^{2k} + \dots + \left(\frac{x_n}{x_1}\right)^{2k} &= \left|\frac{x_1}{x_2}\right|^{2k} + \left|\frac{x_2}{x_3}\right|^{2k} + \dots + \left|\frac{x_n}{x_1}\right|^{2k} \\
&\ge \left|\frac{x_1}{x_2}\right|^{2k-1} + \left|\frac{x_2}{x_3}\right|^{2k-1} + \dots + \left|\frac{x_n}{x_1}\right|^{2k-1} \ge \dots \\
&\ge \left|\frac{x_1}{x_2}\right| + \left|\frac{x_2}{x_3}\right| + \dots + \left|\frac{x_n}{x_1}\right| \ge \frac{x_1}{x_2} + \frac{x_2}{x_3} + \dots + \frac{x_n}{x_1}.
\end{aligned}$$
Từ đó ta thu được BĐT $(2)$. Đẳng thức xảy ra $\iff \left|\dfrac{x_1}{x_2}\right| = \left|\dfrac{x_2}{x_3}\right| = \dots = \left|\dfrac{x_n}{x_1}\right| = 1$ và $\dfrac{x_1}{x_2}, \dfrac{x_2}{x_3}, \dots, \dfrac{x_n}{x_1} > 0 \iff x_1 = x_2 = \dots = x_n > 0$ (hoặc cùng dấu, bằng nhau).

**Bài toán 3.** Xác định tất cả các $\triangle ABC$ sao cho biểu thức sau đạt giá trị nhỏ nhất:
$$\frac{\cos^{2002} A + \cos^{2002} B + \cos^{2002} C}{\cos^{2000} A + \cos^{2000} B + \cos^{2000} C}.$$

*Giải.* Áp dụng BĐT quen thuộc $\cos^2 A + \cos^2 B + \cos^2 C \ge \dfrac{3}{4}$ (dấu bằng xảy ra $\iff \triangle ABC$ đều).
Từ BĐT có $(2\cos A)^2 + (2\cos B)^2 + (2\cos C)^2 \ge 3$.
Áp dụng BĐT $(*)$ cho $a_1 = (2\cos A)^2$, $a_2 = (2\cos B)^2$, $a_3 = (2\cos C)^2$ và $n = 1000$ ta có:
$$(2\cos A)^{2002} + (2\cos B)^{2002} + (2\cos C)^{2002} \ge (2\cos A)^{2000} + (2\cos B)^{2000} + (2\cos C)^{2000}.$$
Suy ra:
$$\frac{\cos^{2002} A + \cos^{2002} B + \cos^{2002} C}{\cos^{2000} A + \cos^{2000} B + \cos^{2000} C} \ge \frac{1}{4}.$$
Đẳng thức xảy ra $\iff \triangle ABC$ đều. Vậy biểu thức trên đạt giá trị nhỏ nhất bằng $\dfrac{1}{4} \iff \triangle ABC$ đều.

**Bài toán 4.** Cho các số nguyên dương $k, n$. Tìm các số thực $x_1, x_2, \dots, x_k$ thỏa mãn:
$$\begin{cases} |x_1| + |x_2| + \dots + |x_k| \ge k & (3) \\ x_1^{2n} + x_2^{2n} + \dots + x_k^{2n} \le k & (4) \end{cases}$$

*Giải.* Từ $(3)$ và áp dụng liên tiếp BĐT $(*)$ ta có:
$$x_1^{2n} + x_2^{2n} + \dots + x_k^{2n} \ge |x_1|^{2n-1} + |x_2|^{2n-1} + \dots + |x_k|^{2n-1} \ge \dots \ge |x_1| + |x_2| + \dots + |x_k| \ge k.$$
Suy ra $x_1^{2n} + x_2^{2n} + \dots + x_k^{2n} \ge k$, cùng với $(4)$ ta đi đến:
Hệ $(3), (4) \iff |x_1| = |x_2| = \dots = |x_k| = 1 \iff x_1 = \pm 1,\; x_2 = \pm 1, \dots,\; x_k = \pm 1$.

**Bài toán 5.** $ABC$ là tam giác bất kì. Chứng minh rằng với mọi số nguyên $n \ge 2$ ta có:
$$\frac{\tan^n \frac{A}{2} + \tan^n \frac{B}{2} + \tan^n \frac{C}{2}}{\tan \frac{A}{2} + \tan \frac{B}{2} + \tan \frac{C}{2}} \ge 3^{(1 - n)/2}. \qquad (5)$$

*Giải.* Áp dụng BĐT quen thuộc $\tan\dfrac{A}{2} + \tan\dfrac{B}{2} + \tan\dfrac{C}{2} \ge \sqrt{3}$ (dấu bằng xảy ra $\iff \triangle ABC$ đều).
Từ BĐT có $\sqrt{3}\tan\dfrac{A}{2} + \sqrt{3}\tan\dfrac{B}{2} + \sqrt{3}\tan\dfrac{C}{2} \ge 3$.
Rõ ràng $\tan\dfrac{A}{2}, \tan\dfrac{B}{2}, \tan\dfrac{C}{2} > 0\;\forall A, B, C \in (0; \pi)$.
Áp dụng BĐT $(*)$ cho $a_1 = \sqrt{3}\tan\dfrac{A}{2}$, $a_2 = \sqrt{3}\tan\dfrac{B}{2}$, $a_3 = \sqrt{3}\tan\dfrac{C}{2}$ ta có:
$$\left(\sqrt{3}\tan\frac{A}{2}\right)^n + \left(\sqrt{3}\tan\frac{B}{2}\right)^n + \left(\sqrt{3}\tan\frac{C}{2}\right)^n \ge \left(\sqrt{3}\tan\frac{A}{2}\right)^{n-1} + \left(\sqrt{3}\tan\frac{B}{2}\right)^{n-1} + \left(\sqrt{3}\tan\frac{C}{2}\right)^{n-1} \ge \dots \ge \sqrt{3}\left(\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2}\right).$$
Từ đó ta thu được BĐT $(5)$. Dấu bằng xảy ra $\iff \triangle ABC$ đều.

Tiếp tục khai thác BĐT $(*)$ còn giúp ta sáng tạo và giải được nhiều bài toán nữa. Rất mong nhận được ý kiến trao đổi từ phía bạn đọc.
