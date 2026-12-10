---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài 42 & Bài tập đề nghị (Bài 44)"
slug: 12-du-lich-the-gioi-qua-cac-bai-toan-hay-42
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 513
month: 3
year: 2020
magazine_pages: "46"
lang: vi
permalink: /thtt/513/12-du-lich-the-gioi-qua-cac-bai-toan-hay-42/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/photos/sec-du-lich.webp' | relative_url }}" alt="Minh họa chuyên mục Du lịch thế giới qua các bài toán hay">
  <figcaption>Chuyên mục Du lịch thế giới qua các bài toán hay — Số 513 (3/2020)</figcaption>
</figure>

## Giải Bài 42 (Pi in the sky, issue 10, 2007)

**Đề bài** *(đăng trong mục Bài tập đề nghị, THTT số 509, tháng 1/2020).* Cho tập hợp khác rỗng $A \subset \mathbb{Z}^+$ thỏa mãn: nếu $a \in A$ thì $4a \in A$ và $[\sqrt{a}] \in A$. Chứng minh $A = \mathbb{Z}^+$.

**Lời giải.**
**(i) Chứng minh $1 \in A$.** Lấy một phần tử bất kì $a \in A$. Xác định dãy $a_0 = a$, $a_{n+1} = [\sqrt{a_n}]$. Bằng quy nạp dễ thấy $a_n \in A$ và $1 \le a_n \le a^{1/2^n}$ với mọi $n \ge 1$. Chọn $k$ đủ lớn sao cho $a^{1/2^k} \le 1{,}5$, khi đó $1 \le a_k \le 1{,}5$, nên $a_k = 1 \in A$.

**(ii) Chứng minh $2^n \in A$ với mọi $n \ge 1$.** Vì $1 \in A$ nên nhân liên tiếp với $4$ cho $2^{2n} \in A$ với mọi $n \ge 1$. Lấy căn bậc hai phần nguyên cho $\sqrt{2^{2n}} = 2^n \in A$ với mọi $n \ge 1$.

**(iii) Chứng minh mọi $m \in \mathbb{Z}^+$ đều thuộc $A$.** Với mỗi $k \ge 1$, tồn tại số nguyên dương $p_k$ sao cho $2^{p_k} < m^{2^k} < 2^{p_k + 1}$. Chọn $k$ đủ lớn để
$$\left(1 + \frac{1}{m}\right)^{2^k} \ge 1 + \frac{2^k}{m} > 4,$$
khi đó ta có chuỗi bất đẳng thức
$$2^{p_k} < m^{2^k} < 2^{p_k + 1} < 2^{p_k + 2} < (m+1)^{2^k}. \quad (*)$$
Vì $2^{2(p_k+1)+1} \in A$, lấy phần nguyên căn bậc hai một lần được $\left[\sqrt{2^{2(p_k+1)+1}}\right] = \left[2^{p_k+1}\sqrt{2}\right] \in A$. Tiếp tục áp dụng phép toán $x \mapsto [\sqrt{x}]$ thêm $k$ lần nữa ta thu được một phần tử $x \in A$. Từ $(*)$ ta có
$$m^{2^k} < 2^{p_k+1} \le \left[2^{p_k+1}\sqrt{2}\right] < (m+1)^{2^k},$$
nên sau $k$ lần lấy $[\sqrt{\cdot}]$ ta có $m \le x < m+1$, tức là $x = m \in A$. Vậy $A = \mathbb{Z}^+$.

*Nhận xét (Như Hoàng — Hà Nội):* Kỳ này chưa có bạn đọc gửi lời giải đúng cho bài toán.

## Bài tập đề nghị — Bài 44

Tìm hằng số thực $C$ nhỏ nhất sao cho bất đẳng thức
$$|x^3 + y^3 + z^3 + 1| \le C |x^5 + y^5 + z^5 + 1|$$
đúng với mọi số thực $x, y, z$ thỏa mãn $x + y + z = -1$.
*(Khánh Hữu — Hà Nội; hạn gửi lời giải: 31/4/2020)*
