---
layout: thtt_article
title: "Trực quan trong giải toán?"
slug: "08-truc-quan-trong-giai-toan"
section: "Diễn đàn dạy học Toán"
author: "Tưởng Minh Minh (Lệ Thủy – Quảng Bình)"
issue: 277
month: "07"
year: 2000
magazine_pages: "11, 8"
pages: "11, 8"
lang: vi
permalink: /thtt/277/08-truc-quan-trong-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học Toán">
</figure>

Trong việc giải toán, nhiều khi trực quan giúp chúng ta tìm ra lời giải. Tuy nhiên, trực quan không phải lúc nào cũng dẫn đến dự đoán chính xác; không ít trường hợp, từ trực quan đã tạo ra những ngộ nhận đáng tiếc.

Bài toán sau đây là một ví dụ minh họa:

**Bài toán:** *Cho hypebol $(H): y = x + \dfrac{1}{x}$. Tìm hai điểm $M, N$ trên hai nhánh phân biệt của $(H)$ sao cho độ dài $MN$ nhỏ nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/figures/truc-quan-hypebol.svg' | relative_url }}" alt="Đồ thị hypebol y = x + 1/x và hai điểm cực trị A(1,2), B(-1,-2)">
</figure>

Nhiều học sinh sau khi vẽ $(H)$ đã vội vàng khẳng định là giá trị nhỏ nhất của $MN$ là khoảng cách giữa hai điểm cực trị $AB = 2\sqrt{5}$ với $A(1, 2)$; $B(-1, -2)$, sau đó cố gắng chứng minh bằng phương pháp hình học rằng $A, B$ là hai điểm cần tìm.

Ta giải bằng phương pháp đại số:

Vì $M, N$ là hai điểm thuộc hai nhánh phân biệt của $(H)$ nên chúng có tọa độ

$$M\left(a;\; a + \frac{1}{a}\right);\quad N\left(-b;\; -b - \frac{1}{b}\right) \quad \text{với } a, b > 0.$$

Ta có:

$$\begin{aligned}
MN^2 &= (a + b)^2 + \left(a + b + \frac{1}{a} + \frac{1}{b}\right)^2 \\
&= (a + b)^2\left[1 + \left(1 + \frac{1}{ab}\right)^2\right] \\
&= (a + b)^2\left(2 + \frac{1}{a^2b^2} + \frac{2}{ab}\right) \\
&\ge 4ab\left(2 + \frac{1}{a^2b^2} + \frac{2}{ab}\right) = 4\left(2ab + \frac{1}{ab} + 2\right) \\
&\ge 4(2\sqrt{2} + 2) = 8(1 + \sqrt{2}) \\
\Rightarrow MN &\ge 2\sqrt{2(1 + \sqrt{2})}.
\end{aligned}$$

Đẳng thức xảy ra $\Leftrightarrow a = b = \sqrt[4]{1/2} \approx 0{,}84$.

Vậy với $M = \left(\sqrt[4]{1/2};\; \sqrt[4]{1/2} + \sqrt[4]{2}\right)$; $N = \left(-\sqrt[4]{1/2};\; -\sqrt[4]{1/2} - \sqrt[4]{2}\right)$ thì $MN = 2\sqrt{2(1 + \sqrt{2})}$ là giá trị nhỏ nhất.

Lưu ý rằng $2\sqrt{2(1 + \sqrt{2})} \approx 4{,}39 < 2\sqrt{5} \approx 4{,}47$.

Đường thẳng $MN$ chính là trục đối xứng của hypebol $(H)$.

> **LTS.** Trong đề thi tuyển sinh vào đại học của một số trường mấy năm gần đây có xuất hiện loại toán này và nhiều học sinh đã mắc sai lầm như tác giả phát hiện. Nếu quay đồ thị quanh tâm $O$ một góc $22^\circ 30'$ (ngược chiều kim đồng hồ) thì trực quan sẽ giúp cho các bạn dự đoán... chính xác.
