---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 537 & Phương trình có nghiệm thuộc tập xác định của hàm số không?"
slug: "12-sai-lam-o-dau-phuong-trinh-co-nghiem-thuoc-tap-xac-dinh"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Thanh Giang"
issue: 541
month: 7
year: 2022
magazine_pages: "47, 46"
pages: "47, 46"
lang: vi
permalink: /thtt/541/12-sai-lam-o-dau-phuong-trinh-co-nghiem-thuoc-tap-xac-dinh/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/541/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Lời giải có đúng không? *(Đề đăng trên TH&TT số 537, tháng 3 năm 2022)*

**Phân tích sai lầm.** Sai lầm của bạn Minh chính là sử dụng công thức $n(A \cup B) = n(A) + n(B)$ với $A, B$ là các tập có hữu hạn phần tử. Công thức này sai vì những phần tử thuộc $A \cap B$ được tính $2$ lần ($1$ lần trong $A$ và $1$ lần trong $B$). Công thức đó chỉ đúng nếu có thêm giả thiết $A \cap B = \varnothing$. Còn trong trường hợp tổng quát, với $A, B$ là các tập có hữu hạn phần tử thì $n(A \cup B) = n(A) + n(B) - n(A \cap B)$.

Do đó, số số tự nhiên có $6$ chữ số, trong đó chữ số $1$ xuất hiện $2$ lần, chữ số $2$ xuất hiện $2$ lần, các chữ số $3, 4$ mỗi chữ số xuất hiện $1$ lần, đồng thời các chữ số $1$ không đứng cạnh nhau, các chữ số $2$ không đứng cạnh nhau, là $180 - (60 + 60 - a)$, với $a$ là số số tự nhiên có $6$ chữ số thỏa mãn cả hai điều kiện các chữ số $1$ đứng cạnh nhau và các chữ số $2$ đứng cạnh nhau.

**Lời giải đúng như sau.** Gọi $A$ là tập hợp tất cả các số tự nhiên có $6$ chữ số, trong đó chữ số $1$ xuất hiện $2$ lần, chữ số $2$ xuất hiện $2$ lần, các chữ số $3, 4$ mỗi chữ số xuất hiện $1$ lần. Mỗi phần tử của $A$ là một hoán vị $6$ chữ số $1, 1, 2, 2, 3, 4$. Có $\dfrac{6!}{2! \cdot 2!} = 180$ hoán vị. Do đó $n(A) = 180$.

Gọi $B_1$ là tập hợp các số thuộc $A$ mà các chữ số $1$ luôn đứng cạnh nhau. Ta có $n(B_1) = \dfrac{5!}{2!} = 60$.

Gọi $B_2$ là tập hợp các số thuộc $A$ mà các chữ số $2$ luôn đứng cạnh nhau. Ta có $n(B_2) = \dfrac{5!}{2!} = 60$.

Khi đó, $B_1 \cap B_2$ là tập hợp các số thuộc $A$ mà các chữ số $1$ luôn đứng cạnh nhau đồng thời các chữ số $2$ luôn đứng cạnh nhau. Ta có $n(B_1 \cap B_2) = 4! = 24$.

Tập $B_1 \cup B_2$ có số phần tử là:
$$n(B_1 \cup B_2) = n(B_1) + n(B_2) - n(B_1 \cap B_2) = 60 + 60 - 24 = 96.$$

Ta thấy $(B_1 \cup B_2) \subset A$ nên $n(A \setminus (B_1 \cup B_2)) = n(A) - n(B_1 \cup B_2) = 180 - 96 = 84$.

Vậy số số tự nhiên cần tìm là $84$ số.

*Nhận xét.* Chỉ có bạn Trần Cẩm Tú (Thanh Hóa) phát hiện được sai lầm và đưa ra lời giải đúng. — **KIHIVI**

## Phương trình có nghiệm thuộc tập xác định của hàm số không?

**Bài toán.** *Tìm nghiệm của phương trình $3^x \cdot 4^{\frac{x^2 + 2}{3}} = 144$ thuộc tập xác định của hàm số $y = \lg(x^2 - 10x)$.*

**Một học sinh đã giải bài toán như sau:**

Gọi $D$ là tập xác định của hàm số $y = \lg(x^2 - 10x)$. Ta có:
$$x \in D \Leftrightarrow x^2 - 10x > 0 \Leftrightarrow \left[\begin{array}{l} x < 0 \\ x > 10 \end{array}\right. \Rightarrow D = (-\infty; 0) \cup (10; +\infty).$$

Ta có:
$$3^x \cdot 4^{\frac{x^2 + 2}{3}} = 144 \Leftrightarrow 3^x \cdot 4^{\frac{x^2 + 2}{3}} = 3^2 \cdot 4^2 \Leftrightarrow \begin{cases} 3^x = 3^2 \\ 4^{\frac{x^2 + 2}{3}} = 4^2 \end{cases} \Leftrightarrow \begin{cases} x = 2 \\ \dfrac{x^2 + 2}{3} = 2 \end{cases} \Leftrightarrow \begin{cases} x = 2 \\ x = \pm 2 \end{cases} \Leftrightarrow x = 2.$$

Khi đó $x = 2 \notin D$. Vậy phương trình không có nghiệm thuộc tập xác định của hàm số đã cho.

*Theo em lời giải trên có đúng không?*

**Nguyễn Thanh Giang** *(GV THPT chuyên Hưng Yên, Hưng Yên)*
