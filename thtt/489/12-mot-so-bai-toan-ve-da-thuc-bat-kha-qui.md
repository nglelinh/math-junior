---
layout: thtt_article
title: "Một số bài toán về đa thức bất khả qui"
slug: 12-mot-so-bai-toan-ve-da-thuc-bat-kha-qui
section: "Phương pháp giải toán"
author: "Trần Văn Hạnh (Đại học Phạm Văn Đồng, Quảng Ngãi)"
issue: 489
month: "03"
year: 2018
magazine_pages: "36–38"
pages: [38, 39, 40]
lang: vi
permalink: /thtt/489/12-mot-so-bai-toan-ve-da-thuc-bat-kha-qui/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/photos/header-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

## 1. Đặt vấn đề
Đa thức bất khả qui là khái niệm quan trọng trong lý thuyết phương trình đại số và thường xuất hiện trong các kỳ thi học sinh giỏi THPT. Bài viết đúc kết hai vấn đề: (1) Tìm đa thức bất khả qui có bậc nhỏ nhất nhận một số thực cho trước làm nghiệm; (2) Phương pháp chứng minh một đa thức bất khả qui.

## 2. Hệ thống một số kiến thức liên quan
- **Định nghĩa:** Đa thức $p(x) \in \mathbb{Z}[x]$ được gọi là bất khả qui trên $\mathbb{Z}[x]$ nếu nó không viết được dưới dạng tích của hai đa thức có bậc không nhỏ hơn $1$ với các hệ số nguyên.
- **Định lý 2.1.** Nếu $p(x) \in \mathbb{Z}[x]$ có bậc $n > 1$ bất khả qui trên $\mathbb{Z}[x]$ thì nó cũng bất khả qui trên $\mathbb{Q}[x]$.
- **Định lý 2.2 (Tiêu chuẩn Eisenstein).** Giả sử $p(x) = a_0 + a_1 x + \dots + a_n x^n \in \mathbb{Z}[x]$, $n > 0$. Nếu có số nguyên tố $q$ sao cho $q \mid a_0, q \mid a_1, \dots, q \mid a_{n-1}$, $q \nmid a_n$ và $q^2 \nmid a_0$ thì $p(x)$ bất khả qui trên $\mathbb{Q}[x]$.
- **Định lý 2.3.** Giả sử $p(x)$ là đa thức bất khả qui thuộc $\mathbb{Z}[x]$. Nếu $f(x) \in \mathbb{Z}[x]$ thì $f(x)$ chia hết cho $p(x)$ hoặc nguyên tố cùng nhau với $p(x)$.

## 3. Đa thức bất khả qui nhận một số thực cho trước làm nghiệm
**Định lý 3.1.** Nếu $p(x) \in \mathbb{Z}[x]$ bất khả qui nhận số thực $u$ làm nghiệm thì $p(x)$ là ước của mọi đa thức nhận $u$ làm nghiệm. Do đó $p(x)$ là đa thức có bậc thấp nhất trong số các đa thức khác $0$ thuộc $\mathbb{Z}[x]$ nhận $u$ làm nghiệm.

*Chứng minh.* Nếu $f(x)$ nhận $u$ làm nghiệm mà $f(x)$ không chia hết cho $p(x)$ thì $(f, p) = 1$, nên tồn tại $h(x), k(x)$ sao cho $f(x)h(x) + p(x)k(x) = 1$. Thay $x = u$ suy ra $0 = 1$ (mâu thuẫn).

**Bài toán 3.1.** Tìm đa thức theo $x$ có bậc nhỏ nhất với hệ số nguyên có một nghiệm là $1 - \sqrt[3]{2} + \sqrt[3]{4}$.  
*Lời giải.* Đặt $u = 1 - \sqrt[3]{2} + \sqrt[3]{4}$ thì $u(\sqrt[3]{2} + 1) = 3 \Rightarrow u\sqrt[3]{2} = 3 - u$. Lập phương hai vế được $u^3 - 3u^2 + 9u - 9 = 0$. Đặt $p(x) = x^3 - 3x^2 + 9x - 9$. Ta có $p(x + 1) = x^3 + 6x - 2$ bất khả qui theo tiêu chuẩn Eisenstein với $q = 2$, suy ra $p(x)$ bất khả qui và là đa thức cần tìm.

**Bài toán 3.2 (VMO 1997).** Tồn tại hay không đa thức $f(x) \in \mathbb{Z}[x]$ thỏa mãn $f(\sqrt[3]{3} + \sqrt[3]{9}) = 3 + \sqrt[3]{3}$?  
*Lời giải.* Đặt $u = \sqrt[3]{3} + \sqrt[3]{9}$, ta có $(u + 1)(1 - \sqrt[3]{3}) = 1 - 3 \Rightarrow (u + 1)\sqrt[3]{3} = u + 3$. Lập phương hai vế được $u^3 - 9u - 12 = 0$. Theo tiêu chuẩn Eisenstein với $p = 3$, $p(x) = x^3 - 9x - 12$ bất khả qui. Chia $f(x) = p(x)q(x) + r(x)$ ($\deg r < 3$), suy ra $r(u) = 3 + \sqrt[3]{3}$.
- TH1: $\deg r = 1$, $r(x) = ax + b \Rightarrow (a - 1)\sqrt[3]{3} + a\sqrt[3]{9} = 3 - b \Rightarrow a - 1 = 0$ và $a = 0$ (vô lý).
- TH2: $\deg r = 2$, $r(x) = ax^2 + bx + c \Rightarrow (a + b)\sqrt[3]{9} + (3a + b)\sqrt[3]{3} + 6a + c = 3 + \sqrt[3]{3} \Rightarrow a = \dfrac{1}{2}, b = -\dfrac{1}{2}, c = 0$, nên $r(x) \notin \mathbb{Z}[x]$. Vậy không tồn tại $f(x)$.

**Bài toán 3.3 (VMO 2017).** Tồn tại hay không đa thức $f(x) \in \mathbb{Z}[x]$ thỏa mãn $\begin{cases} f(1 + \sqrt[3]{2}) = 1 + \sqrt[3]{2} \\ f(1 + \sqrt{5}) = 2 + 3\sqrt{5}? \end{cases}$  
*Lời giải.* Với $u = 1 + \sqrt[3]{2}$, $u$ là nghiệm của $p(x) = x^3 - 3x^2 + 3x - 3$ (bất khả qui theo Eisenstein với $q = 3$). Chia $f(x) = p(x)q(x) + r(x)$ ($\deg r \le 2$), suy ra $r(x) = x$, tức $f(x) = p(x)q(x) + x$. Tương tự, $v = 1 + \sqrt{5}$ là nghiệm của $p'(x) = x^2 - 2x - 4$ bất khả qui, và chia $f(x) = p'(x)q'(x) + r'(x)$ ($\deg r' \le 1$) cho $r'(x) = 3x - 1$. Từ đó $p(x)q(x) - p'(x)q'(x) = 2x - 1$. Vô lý (thay hoặc xét đồng dư/nhân tử — thực tế kiểm tra $2x-1$ trên $\mathbb{Z}[x]$: ở đây bài giải nêu mâu thuẫn vì $p(x), p'(x)$ không thỏa hệ thức này). Vậy không tồn tại $f(x)$.

## 4. Phương pháp chứng minh đa thức bất khả qui

**Bài toán 4.1.** Giả sử $a_1, a_2, \dots, a_n$ là $n$ số nguyên đôi một khác nhau. Chứng minh $p(x) = (x - a_1)(x - a_2)\cdots(x - a_n) - 1$ bất khả qui trên $\mathbb{Z}[x]$.  
*Lời giải.* Giả sử $p(x) = g(x)h(x)$ với $\deg g, \deg h \in [1; n)$. Ta có $g(a_i)h(a_i) = -1 \Rightarrow g(a_i) + h(a_i) = 0, \forall i = 1, \dots, n$. Vì $\deg(g + h) < n$ nên $g(x) + h(x) \equiv 0 \Rightarrow p(x) = -h(x)^2$, mâu thuẫn vì hệ số cao nhất của $p(x)$ là $1$.

**Bài toán 4.2.** Cho $n \in \mathbb{N}^*$. Chứng minh $p(x) = (x + 1^2)(x + 2^2)\cdots(x + n^2) + 1$ bất khả qui trên $\mathbb{Z}[x]$.  
*Lời giải.* Giả sử $p(x) = g(x)h(x)$ với hệ số cao nhất bằng $1$, $\deg g, \deg h \in [1; n)$. Ta có $g(-k^2)h(-k^2) = 1 \Rightarrow g(-k^2) = h(-k^2)$ với $k = 1, \dots, n$. Do $\deg(g - h) < n$ nên $g(x) \equiv h(x) \Rightarrow p(0) = (n!)^2 + 1 = h(0)^2$, vô lý.

**Bài toán 4.3.** Cho $n \in \mathbb{N}, n > 1$. Chứng minh $p(x) = x^n + 5x^{n-1} + 3$ bất khả qui trên $\mathbb{Z}[x]$.  
*Lời giải.* Với $n = 2$, $x^2 + 5x + 3$ bất khả qui. Với $n \ge 3$, giả sử $p(x) = g(x)h(x)$ với $\deg g = k > 1$. Vì $p(0) = 3$ nên $|g(0)| = 1$ hoặc $|g(0)| = 3$. Nếu $|g(0)| = 1$, gọi $a_1, \dots, a_k \in \mathbb{C}$ là nghiệm của $g(x)$, có $|a_1 \cdots a_k| = 1$ và $a_i^{n-1}(a_i + 5) = -3$, suy ra $|g(-5)| = |(a_1 + 5)\cdots(a_k + 5)| = 3^k$. Mặt khác $p(-5) = 3 \Rightarrow |g(-5)| \in \{1, 3\}$, mâu thuẫn vì $k > 1$. Trường hợp $|g(0)| = 3$ xét tương tự với $h(x)$ (hoặc $|g(0)|=3 \Rightarrow |h(0)|=1$). Vậy $p(x)$ bất khả qui.

## 5. Bài tập tương tự
1. Tìm đa thức của $x$ có bậc nhỏ nhất với hệ số nguyên nhận $\sqrt{2} + \sqrt[3]{3}$ làm nghiệm.
2. Cho $a_1, \dots, a_n$ là $n$ số nguyên đôi một khác nhau. Chứng minh $p(x) = (x - a_1)^2 \cdots (x - a_n)^2 + 1$ bất khả qui trên $\mathbb{Z}[x]$.
3. Cho $n \in \mathbb{N}^*$. Chứng minh $p(x) = (x^2 + 1^2)\cdots(x^2 + n^2) + 1$ bất khả qui trên $\mathbb{Z}[x]$.
