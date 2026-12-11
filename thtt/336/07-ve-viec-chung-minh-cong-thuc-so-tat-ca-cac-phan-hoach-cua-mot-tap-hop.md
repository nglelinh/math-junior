---
layout: thtt_article
title: "Về việc chứng minh công thức số tất cả các phân hoạch của một tập hợp"
slug: "07-ve-viec-chung-minh-cong-thuc-so-tat-ca-cac-phan-hoach-cua-mot-tap-hop"
section: "Bạn đọc tìm tòi"
author: "La Văn Thịnh (SV K49, AIT, ĐHKHTN – ĐHQG Hà Nội)"
issue: 336
month: "06"
year: 2005
magazine_pages: "12"
pages: "12"
lang: vi
permalink: /thtt/336/07-ve-viec-chung-minh-cong-thuc-so-tat-ca-cac-phan-hoach-cua-mot-tap-hop/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/photos/banner-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Trong bài viết *"Một bài toán về phân hoạch một tập hợp"* của tác giả Trần Tuyết Thanh đăng trên số 328 tạp chí THTT (tháng 10/2004) có nêu công thức của $S(n, k)$ là số tất cả các phân hoạch của tập hợp $A$ gồm $n$ phần tử thành $k$ tập khác rỗng với $k, n$ nguyên và $n \ge k > 0$. Khi nêu công thức còn một phần chưa được chứng minh như sau:
$$\frac{1}{(n + 1)!}\sum_{j=1}^{n+1} (-1)^{n+1-j} \cdot C_{n+1}^j \cdot j^{n+1} = 1, \quad \forall n \ge 1. \tag{7}$$

Sau đây là chứng minh của tôi cho công thức trên.

Trước hết, ta phân tích phân thức
$$P(x) = \frac{x^n}{(x - 1)(x - 2)\dots(x - (n + 1))}$$
thành tổng các phân thức có dạng $\dfrac{a_i}{x - i}$, với $a_i$ là hằng số, $i = 1, 2, \dots, n + 1$. Tức là:
$$P(x) = \frac{a_1}{x - 1} + \frac{a_2}{x - 2} + \dots + \frac{a_{n+1}}{x - (n + 1)}.$$
Quy đồng vế phải và đồng nhất các hệ số ở hai vế ta được:
$$x^n = a_1(x - 2)\dots(x - n - 1) + \dots + a_j(x - 1)\dots(x - j + 1)(x - j - 1)\dots(x - n - 1) + \dots + a_{n+1}(x - 1)\dots(x - n) \tag{*}$$
$$\Rightarrow a_1 + a_2 + \dots + a_{n+1} = 1. \tag{**}$$
Cho $x = j$ ($j = 1, 2, \dots, n + 1$) trong $(*)$ ta được:
$$j^n = a_j (j - 1)(j - 2)\dots 1 \cdot (-1)\dots (j - (n + 1))$$
Nhân hai vế với $j$:
$$j^{n+1} = j \cdot a_j [j(j - 1)\dots 1] \cdot [(n + 1) - j](n - j)\dots 1 \cdot (-1)^{n+1-j} / j = (-1)^{n+1-j} \cdot a_j \cdot (j!)[(n + 1) - j]!$$
$$\Rightarrow \frac{(-1)^{n+1-j} \cdot C_{n+1}^j \cdot j^{n+1}}{(n + 1)!} = \frac{(-1)^{n+1-j} \cdot j^{n+1}}{j![(n + 1) - j]!} = a_j.$$
Từ đó và từ $(**)$ có:
$$\frac{1}{(n + 1)!}\sum_{j=1}^{n+1} (-1)^{n+1-j} \cdot C_{n+1}^j \cdot j^{n+1} = \sum_{j=1}^{n+1} a_j = 1 \quad (\text{đpcm}).$$
Vậy công thức (7) được chứng minh. Như vậy công thức
$$S(n, k) = \frac{1}{k!}\sum_{j=1}^{k} (-1)^{k-j} C_k^j \cdot j^n$$
được chứng minh trọn vẹn.
