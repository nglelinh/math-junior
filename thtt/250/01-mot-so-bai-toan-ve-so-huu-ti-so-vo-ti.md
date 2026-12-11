---
layout: thtt_article
title: "Một số bài toán về số hữu tỉ - số vô tỉ"
slug: "01-mot-so-bai-toan-ve-so-huu-ti-so-vo-ti"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Ngọc Bình Phương (TP. Hồ Chí Minh)"
issue: 250
month: "04"
year: 1998
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/250/01-mot-so-bai-toan-ve-so-huu-ti-so-vo-ti/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/250/photos/trung-hoc-co-so.webp' | relative_url }}" alt="Dành cho các bạn Trung học cơ sở">
</figure>

Chúng ta đã biết:

**Định lí.** *Nếu $a$ là số nguyên dương không chính phương thì $\sqrt{a}$ là số vô tỉ.*

**Tổng quát.** *Nếu $a$ là số nguyên dương không là lũy thừa bậc $n$ của bất kì số nguyên dương nào thì $\sqrt[n]{a}$ là số vô tỉ ($n \in \mathbb{Z};\; n \ge 2$).*

Sau đây là một số bài toán áp dụng.

## Các bài toán và lời giải

### Bài 1
Chứng minh rằng số $a = \sqrt{2} + \sqrt{3}$ là số vô tỉ.

**Giải.** Giả sử $a$ là số hữu tỉ, ta có:
$$a^2 = 5 + 2\sqrt{6} \Rightarrow \sqrt{6} = \frac{a^2 - 5}{2} \text{ là số hữu tỉ (vô lí).}$$

Vậy $a = \sqrt{2} + \sqrt{3}$ là số vô tỉ (đpcm).

### Bài 2
Cho $\sqrt{n}$ là nghiệm của phương trình $x^3 + ax^2 + bx + c = 0$ với $a, b, c \in \mathbb{Q}$, $n$ là số tự nhiên không chính phương. Tìm các nghiệm còn lại.

**Giải.** Ta có:
$$n\sqrt{n} + na + b\sqrt{n} + c = 0 \Leftrightarrow (n + b)\sqrt{n} + na + c = 0.$$

Nếu $n + b \ne 0$ thì $\sqrt{n} = \dfrac{-(na + c)}{n + b} \in \mathbb{Q}$ (vô lí).

Vậy $n + b = 0$ và $na + c = 0 \Rightarrow b = -n$ và $c = -na$.

Thế các giá trị của $b$ và $c$ vào phương trình, ta được:
$$x^3 + ax^2 - nx - na = 0 \Leftrightarrow (x^2 - n)(x + a) = 0.$$

Từ đó ta thấy ngoài nghiệm $x = \sqrt{n}$, phương trình còn có các nghiệm $x = -\sqrt{n}$, $x = -a$ với $a \in \mathbb{Q}$.

### Bài 3
Giả sử cho hai thùng đựng nước với dung tích lớn tùy ý và hai cái gáo có dung tích lần lượt là $\sqrt{2}$ lít và $2 - \sqrt{2}$ lít. Hỏi có thể dùng hai cái gáo đó để chuyển $1$ lít nước từ thùng này sang thùng kia được hay không? Tại sao? *(Đề thi tuyển vào lớp 10 trường ĐHSP Hà Nội, 1995).*

**Giải.** Giả sử có thể dùng gáo 1 (dung tích $\sqrt{2}$) và gáo 2 (dung tích $2 - \sqrt{2}$) để chuyển được $1$ lít nước từ bình $A$ sang bình $B$ bằng cách đong $m$ gáo 1 và $n$ gáo 2 với $m, n \in \mathbb{Z}$ ($m > 0$ nếu đong từ $A$ sang $B$ và $m < 0$ nếu đong từ $B$ sang $A$; tương tự đối với $n$). Khi đó:
$$m\sqrt{2} + n(2 - \sqrt{2}) = 1 \Leftrightarrow (m - n)\sqrt{2} + 2n - 1 = 0.$$

Nếu $m \ne n$ thì $\sqrt{2} = \dfrac{2n - 1}{n - m} \in \mathbb{Q}$ (vô lí).

Vậy $m = n = \dfrac{1}{2}$ (mâu thuẫn với $m, n \in \mathbb{Z}$).

**Kết luận:** Không thể dùng hai cái gáo đó để chuyển $1$ lít nước từ thùng này sang thùng kia.

### Bài 4
Chứng minh rằng với mọi số tự nhiên $n$ phương trình sau đây không có nghiệm hữu tỉ:
$$(x + y\sqrt{3})^n = \sqrt{1 + \sqrt{3}} \quad \text{(Vô địch toán Liên Xô, 1987).}$$

**Giải.** Với $n = 1$, giả sử $\exists x, y \in \mathbb{Q}$ thỏa mãn:
$$x + y\sqrt{3} = \sqrt{1 + \sqrt{3}} \Rightarrow (x + y\sqrt{3})^2 = 1 + \sqrt{3} \Leftrightarrow x^2 + 3y^2 - 1 = (1 - 2xy)\sqrt{3}.$$

Nếu $1 - 2xy \ne 0$ thì $\sqrt{3} = \dfrac{x^2 + 3y^2 - 1}{1 - 2xy} \in \mathbb{Q}$ (vô lí).

Vậy $1 - 2xy = 0$ và $x^2 + 3y^2 - 1 = 0$.

Rút $y$ từ $1 - 2xy = 0$ thế vào $x^2 + 3y^2 - 1 = 0$ ta được:
$$4x^4 - 4x^2 + 3 = 0.$$

Phương trình này vô nghiệm nên không tồn tại $x, y \in \mathbb{Q}$ thỏa $x + y\sqrt{3} = \sqrt{1 + \sqrt{3}}$.

Nếu $x, y \in \mathbb{Q}$ thì $(x + y\sqrt{3})^n = x_1 + y_1\sqrt{3}$ với $x_1, y_1 \in \mathbb{Q}$ (dễ dàng chứng minh được bằng cách khai triển nhị thức Newton).

Do đó nếu $\exists n \in \mathbb{N}$ và $x, y \in \mathbb{Q}$ sao cho $(x + y\sqrt{3})^n = \sqrt{1 + \sqrt{3}}$ thì $\exists x_1, y_1 \in \mathbb{Q}$ sao cho $x_1 + y_1\sqrt{3} = \sqrt{1 + \sqrt{3}}$. Đây là điều mà ta đã chứng minh là không thể xảy ra.

### Bài 5
Chứng minh rằng $\sqrt[3]{2}$ không thể biểu diễn được ở dạng $p + q\sqrt{r}$ trong đó $p, q, r \in \mathbb{Q},\; r > 0$.

**Giải.** Giả sử $\exists p, q, r \in \mathbb{Q},\; r > 0$ thỏa $p + q\sqrt{r} = \sqrt[3]{2}$.

Ta có:
$$p^3 + 3p^2q\sqrt{r} + 3pq^2r + q^3r\sqrt{r} = 2 \Leftrightarrow (3p^2q + q^3r)\sqrt{r} = 2 - p^3 - 3pq^2r.$$

- Nếu $3p^2q + q^3r \ne 0$ thì:
$$\sqrt{r} = \frac{2 - p^3 - 3pq^2r}{3p^2q + q^3r} \in \mathbb{Q} \quad \text{(suy ra } p + q\sqrt{r} = \sqrt[3]{2} \in \mathbb{Q}\text{, vô lí).}$$

- Nếu $3p^2q + q^3r = 0 \Leftrightarrow q(3p^2 + q^2r) = 0 \Leftrightarrow \begin{cases} q = 0 \\ \text{hoặc } p = q = 0. \end{cases}$

Rõ ràng không thể xảy ra $p = q = 0$. Nếu $q = 0$ thì $\sqrt[3]{2} = p \in \mathbb{Q}$ (vô lí).

Vậy không tồn tại $p, q, r \in \mathbb{Q},\; r > 0$ thỏa $p + q\sqrt{r} = \sqrt[3]{2}$ (đpcm).

## Bài tập tự giải

1. Chứng minh rằng các số $a = \sqrt[3]{2} + \sqrt[3]{3}$; $b = \sqrt{2} + \sqrt{3} + \sqrt{5}$ đều là các số vô tỉ.
2. Biết phương trình $x^2 + ax + b = 0$ với $a, b \in \mathbb{Q}$ có một nghiệm là $\dfrac{\sqrt{2} - \sqrt{3}}{\sqrt{2} + \sqrt{3}}$. Tìm các cặp số $(a, b)$.
3. Giải phương trình $\sqrt{2\sqrt{3} - 3} = \sqrt{x\sqrt{3}} - \sqrt{y\sqrt{3}}$ với nghiệm hữu tỉ *(Vô địch toán Anh, 1970)*.
4. Cho $a, b, c, d \in \mathbb{Z}$ và $m, n$ là các số nguyên dương không chính phương. Chứng minh rằng điều kiện cần và đủ để $a + b\sqrt{m} = c + d\sqrt{n}$ là $a = c$ và $b\sqrt{m} = d\sqrt{n}$.
5. Cho $a, b$ là hai số hữu tỉ khác không và $n$ là một số nguyên dương. Chứng minh rằng số $x = a\sqrt{n} + b\sqrt{n+1}$ là số vô tỉ.
6. Cho $a, b, c \in \mathbb{Q}$ thỏa $a\sqrt[3]{4} + b\sqrt[3]{2} + c = 0$. Chứng minh rằng $a = b = c = 0$.
