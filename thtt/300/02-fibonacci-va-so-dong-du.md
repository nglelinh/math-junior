---
layout: thtt_article
title: "Fibonacci và số đồng dư"
slug: "02-fibonacci-va-so-dong-du"
section: "Dành cho Trung học cơ sở"
author: "Hoàng Chúng"
issue: 300
month: "06"
year: 2002
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/300/02-fibonacci-va-so-dong-du/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/300/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Phi-bô-na-xi (Fibonacci) (1180 – 1250) là nhà toán học Ý. Năm 22 tuổi, ông cho công bố một tài liệu, trong đó có *"bài toán về đàn thỏ"*, đưa đến dãy số $1, 1, 2, 3, 5, 8, 13, 21, \ldots$, đó là *dãy số Fibonacci* rất nổi tiếng.

Năm 27 tuổi, Fibonacci tham gia một cuộc thi tài về giải toán, do vua Phê-đê-ric II (Frederic II) tổ chức, và đã thắng một cách dễ dàng. Một trong các bài toán đặt ra là:

*Tìm số hữu tỉ sao cho $x^2 \pm 5$ đều là bình phương của một số hữu tỉ.*

Fibonacci đã cho đáp số đúng: $x = \dfrac{41}{12}$.

Không rõ Fibonacci đã tìm ra số đó bằng cách nào, có người đoán lời giải như sau. Giả sử $x^2 + 5 = u^2$, $x^2 - 5 = v^2$. Thế thì $u^2 - v^2 = 10$. Mà $10 = \dfrac{80 \cdot 18}{12^2}$, nên $(u + v)(u - v) = \dfrac{80 \cdot 18}{12^2}$.

Do đó, có thể chọn $u + v = \dfrac{80}{12}$ và $u - v = \dfrac{18}{12}$. Suy ra $u = \dfrac{49}{12}$ và có $x = \dfrac{41}{12}$. Nếu quả Fibonacci đã giải như trên thì thật là tài tình, vì trong thời gian ngắn đã nghĩ ra được rằng $10 = \dfrac{80 \cdot 18}{12^2}$! Nhưng cũng thật khó học tập được gì qua lời giải đó, ngoài sự thán phục!

Có thể mở rộng bài trên nhờ một đẳng thức của Đi-ô-phăng (Diophante) từ gần 1000 năm trước Fibonacci.

Ta gọi *số nguyên dương $d$ là một số đồng dư*, nếu có số hữu tỉ $x$ sao cho $x^2 \pm d$ đều là bình phương của một số hữu tỉ.

Ví dụ: $5$ là một số đồng dư.

**Định lí 1.** *Nếu $d$ và $y^2$ là các số nguyên dương, thì $d$ là số đồng dư khi và chỉ khi $dy^2$ là số đồng dư.*

Thật vậy,
$$x^2 + dy^2 = A^2 \iff \left(\frac{x}{y}\right)^2 + d = \left(\frac{A}{y}\right)^2 \quad \text{và} \quad x^2 - dy^2 = B^2 \iff \left(\frac{x}{y}\right)^2 - d = \left(\frac{B}{y}\right)^2.$$

*Diophante* (thế kỉ thứ 3) đã nhận xét rằng, trong một tam giác vuông có cạnh huyền $c$ và hai cạnh góc vuông $a, b$; ta có:
$$\left(\frac{c}{2}\right)^2 \pm \frac{ab}{2} = \left(\frac{b \pm a}{2}\right)^2$$
($\dfrac{ab}{2}$ là diện tích của tam giác vuông).

Một tam giác vuông có ba cạnh $a, b, c$ đều là số nguyên ($c$ là cạnh huyền) được gọi là một *tam giác Pi-ta-go* và bộ ba số $(a, b, c)$ được gọi là một *bộ ba Pi-ta-go*. Chú ý rằng, trong hai số $a, b$ (cạnh góc vuông) luôn có ít nhất một số chẵn. Ta có:

**Định lí 2.** *Nếu có bộ ba Pi-ta-go $(a, b, c)$ thì $\dfrac{ab}{2}$ là một số đồng dư. Hơn nữa, nếu $\dfrac{ab}{2} = dy^2$ thì $d$ là số đồng dư.*

Bộ ba Pi-ta-go $(a, b, c)$ được xác định bởi $a = p^2 - q^2$; $b = 2pq$ và $c = p^2 + q^2$ $(*)$ (bạn đọc tự giải khi đặt $\dfrac{c + a}{b} = \dfrac{b}{c - a}$ bằng $\dfrac{p}{q}$) trong đó $p, q$ là hai số nguyên tố cùng nhau và chẵn lẻ khác nhau ($a, b$ có thể đổi chỗ cho nhau). Nếu $(a, b, c)$ là một bộ ba Pi-ta-go, thì $(ka, kb, kc)$ cũng là một bộ ba Pi-ta-go, với $k$ là số nguyên dương bất kì.

Cho $(p, q)$ một số giá trị, chẳng hạn $(2, 1), (3, 2), (4, 1), (4, 3), (5, 2), (5, 4), \ldots$ ta có một số bộ ba Pi-ta-go $(3, 4, 5)$, $(5, 12, 13)$, $(8, 15, 17)$, $(7, 24, 25)$, $(21, 20, 29)$, $(9, 40, 41), \ldots$

- Từ bộ $(3, 4, 5)$, có $3 \cdot 2 = 6$ là số đồng dư:
  $$\left(\frac{5}{2}\right)^2 \pm 6 = \left(\frac{4 \pm 3}{2}\right)^2.$$
- Từ bộ $(5, 12, 13)$, có $5 \cdot 6 = 30$ là số đồng dư.
- Từ $(8, 15, 17)$ có $15 \cdot 4 = 60$ là số đồng dư. Ngoài ra $15 \cdot 4 = 15 \cdot 2^2$, nên $15$ là số đồng dư:
  $$\left(\frac{17}{4}\right)^2 \pm 15 = \left(\frac{15 \pm 8}{4}\right)^2.$$
- Từ bộ $(9, 40, 41)$ có $9 \cdot 20 = 3^2 \cdot 2^2 \cdot 5 = 5 \cdot 6^2$ là số đồng dư, do đó $5$ là số đồng dư:
  $$\left(\frac{41}{2 \cdot 6}\right)^2 \pm 5 = \left(\frac{40 \pm 9}{2 \cdot 6}\right)^2.$$

Có thể chứng minh được **định lí đảo của định lí 2** *(bản gốc in nhầm "định lí 1")*:

*Nếu $d$ là một đồng dư thì tồn tại một tam giác Pi-ta-go có diện tích $dy^2$, với $y$ là một số nguyên nào đó.*

Như vậy, ta có điều kiện cần và đủ để một số $d$ cho trước là đồng dư. Tuy nhiên, việc sử dụng tiêu chuẩn này nói chung là rất khó khăn. Để thấy điều này, bạn chỉ cần xét xem trong các số $1, 2, 3, 4, 14, 21$, số nào là số đồng dư, số nào không.

Fibonacci đã chứng minh rằng:
*Mọi số có dạng $mn(m + n)(m - n)$ nếu $m + n$ chẵn, hoặc $4mn(m + n)(m - n)$ nếu $m + n$ lẻ, đều là số đồng dư.*

Thực ra, kết quả này có thể suy dễ dàng từ các đẳng thức $(*)$ xác định các bộ ba Pi-ta-go và các định lí 1, 2 ở trên: *Mọi số có dạng $mn(m + n)(m - n)$ với $m, n$ nguyên dương và $m \ne n$, đều là số đồng dư.*

Đẳng thức của Diophante sẽ được viết dưới dạng:
$$\left(\frac{m^2 + n^2}{2}\right)^2 \pm mn(m^2 - n^2) = \left(\frac{m^2 - n^2 \pm 2mn}{2}\right)^2.$$

Năm 1983, nhà toán học J. B. Tunnell đã chứng minh một điều kiện cần khác để một số $d$ là đồng dư:

*Nếu $d$ là một số đồng dư lẻ thì số cách viết $d$ dưới dạng $2x^2 + y^2 + 8z^2$ trong đó $x, y, z$ là số nguyên và $z$ là số lẻ, bằng số cách viết $d$ dưới dạng đó với $z$ là số chẵn.*

**Ví dụ:** Xét số $19$. Có thể viết $19$ dưới dạng trên theo $8$ cách khác nhau với $z$ lẻ:
$$2(\pm 1)^2 + (\pm 3)^2 + 8(\pm 1)^2,$$
còn với $z$ chẵn thì chỉ viết được theo $4$ cách khác nhau:
$$2(\pm 3)^2 + (\pm 1)^2 + 8(0)^2,$$
do đó $19$ không phải là số đồng dư.

Định lí đảo của định lí Tunnell chưa được chứng minh hay bác bỏ (1994).

**Nhờ các bạn giải tiếp các bài toán sau đây:**
1) Chứng minh định lí đảo của định lí 2.
2) Trong các số $11, 14, 17, 21$, số nào là số đồng dư, số nào không?
3) Chứng minh rằng một số chính phương không thể là số đồng dư.
