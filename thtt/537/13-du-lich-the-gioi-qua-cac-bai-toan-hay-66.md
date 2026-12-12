---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 66 & Đề bài toán 68"
slug: "13-du-lich-the-gioi-qua-cac-bai-toan-hay-66"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu (Hà Nội)"
issue: 537
month: 3
year: 2022
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/537/13-du-lich-the-gioi-qua-cac-bai-toan-hay-66/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## BÀI TOÁN 66

*Giả sử $f(n)$ là hàm số xác định trên tập hợp số tự nhiên dương và lấy giá trị trong tập hợp đó. Chứng minh rằng nếu với mỗi $n$ mà có bất đẳng thức $f(n + 1) > f(f(n))$ thì với mỗi $n$ sẽ có đẳng thức $f(n) = n$.*

**Lời giải.**

### Cách 1

Trước hết ta chứng minh mệnh đề: *Với mỗi số tự nhiên $k \ge 1$ và mọi $n \ge k$ ta có $f(n) \ge k$.*

Chứng minh bằng quy nạp theo $k$. Với $k = 1$, mệnh đề đúng vì $f(n) \in \mathbb{N}^*$. Giả sử mệnh đề đúng với $k$. Xét $n \ge k + 1$: ta có $n - 1 \ge k$, theo giả thiết quy nạp $f(n - 1) \ge k$ và do đó $f(f(n - 1)) \ge k$. Theo giả thiết bài toán $f(n) > f(f(n - 1)) \ge k \Rightarrow f(n) \ge k + 1$. Mệnh đề được chứng minh, suy ra $f(k) \ge k$ với mọi $k \in \mathbb{N}^*$.

Giả sử tồn tại $m \in \mathbb{N}^*$ sao cho $f(m) > m$. Gọi $A = \{f(n) \mid n > m\}$ và $l = f(p) = \min A$. Ta có $p - 1 \ge m$, nên:
- nếu $p - 1 > m$ thì $f(p - 1) \ge p - 1 > m$;
- nếu $p - 1 = m$ thì $f(p - 1) = f(m) > m$.

Suy ra $q = f(f(p - 1)) \in A$, nhưng theo giả thiết $f(p) > f(f(p - 1)) = q$, tức $q < l$, mâu thuẫn với tính nhỏ nhất của $l$. Vậy $f(n) = n$ với mọi $n \in \mathbb{N}^*$.

### Cách 2

Đặt $d = \min\{f(n) \mid n \in \mathbb{Z}^+\}$ và $f(m) = d$. Nếu $m > 1$ thì $d = f(m) > f(f(m - 1))$, mâu thuẫn, nên $m = 1$, tức $f(1)$ là giá trị nhỏ nhất duy nhất. Tương tự $f(2) = \min\{f(n) \mid n \ge 2\}$ và $f(1) < f(2)$ (nếu $f(1) = f(2)$ thì $f(1) = f(2) > f(f(1))$, vô lý). Quy nạp suy ra $f(1) < f(2) < f(3) < \dots$, kéo theo $f(n) \ge n$ với mọi $n \in \mathbb{Z}^+$.

Nếu tồn tại $k$ sao cho $f(k) > k$ thì $f(k) \ge k + 1 \Rightarrow f(k + 1) > f(f(k)) \ge f(k + 1)$, vô lý. Vậy $f(n) = n$ với mọi $n \in \mathbb{Z}^+$.

*NHƯ HOÀNG*

---

## BÀI TẬP ĐỀ NGHỊ — BÀI TOÁN 68

*Giả sử $n(r)$ là số tất cả các điểm có tọa độ nguyên trên một đường tròn có bán kính $r > 1$. Chứng minh rằng $n(r) < 6\sqrt[3]{\pi r^2}$.*

*KHÁNH HỮU (Hà Nội)*
