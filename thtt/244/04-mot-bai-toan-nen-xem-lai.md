---
layout: thtt_article
title: "Một bài toán nên xem lại"
slug: "04-mot-bai-toan-nen-xem-lai"
section: "Ống kính cải cách dạy và học toán"
author: "Đoàn Mai (Hà Nội)"
issue: 244
month: "10"
year: 1997
magazine_pages: "10"
pages: "10"
lang: vi
permalink: /thtt/244/04-mot-bai-toan-nen-xem-lai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/244/photos/ong-kinh-cai-cach.webp' | relative_url }}" alt="Ống kính cải cách dạy và học toán — THTT Số 244">
</figure>

Trong SGK Hình học 12 của Nguyễn Gia Cốc (NXB Giáo dục 1992), trang 42–43 có một phần in chữ nhỏ như sau:

> *"Bài toán: Cho hai đường thẳng cắt nhau $(d)$ và $(d')$ có phương trình lần lượt là $Ax + By + C = 0$ và $A'x + B'y + C' = 0$. Mọi đường thẳng qua giao điểm của $(d)$ và $(d')$ có phương trình dạng $Ax + By + C = \lambda(A'x + B'y + C')$ với $\lambda \in \mathbb{R}$.*
>
> *Giải:*
> *a) $Ax + By + C = \lambda(A'x + B'y + C') \Leftrightarrow (A - \lambda A')x + (B - \lambda B')y + (C - \lambda C') = 0\;(D)$. Vì $A/A' \ne B/B'$ nên $A - \lambda A'$ và $B - \lambda B'$ không đồng thời bằng $0$. Phương trình $(D)$ là phương trình của đường thẳng.*
> *b) Gọi $I(x_0, y_0)$ là giao điểm của $(d)$ và $(d')$, rõ ràng là $Ax_0 + By_0 + C = 0$ và $A'x_0 + B'y_0 + C' = 0$. Từ đó suy ra $Ax_0 + By_0 + C - \lambda(A'x_0 + B'y_0 + C') = 0$, nghĩa là $I(x_0, y_0) \in (D)$."*

Chúng tôi xin được góp ý như sau:

1. Trong cách phát biểu bài toán có điểm không chính xác. Cụ thể là đường thẳng $(d')$ cũng là một đường thẳng đi qua giao điểm của $(d)$ và $(d')$, nhưng phương trình của nó không thể có dạng $Ax + By + C = \lambda(A'x + B'y + C')$ (với mọi $\lambda \in \mathbb{R}$).
2. Phần lời giải cũng chưa thỏa đáng, bởi lẽ chưa đáp ứng được yêu cầu của bài toán. Cụ thể là mới chỉ chứng minh được $(D)$ là phương trình của đường thẳng đi qua giao điểm $I$ của $(d)$ và $(d')$ mà chưa chứng minh được mọi đường thẳng qua $I$ đều có phương trình dạng $(D)$.

Theo ý chúng tôi, phần bài toán nên sửa câu *"mọi đường thẳng qua giao điểm..."* thành *"mọi đường thẳng khác $(d')$ và đi qua giao điểm..."* và phần lời giải nên sửa lại hoàn toàn. Chúng tôi xin nêu một lời giải như sau để các bạn tham khảo và cho ý kiến thêm:

Gọi $(\Delta)$ là một đường thẳng tùy ý khác $(d')$ và đi qua giao điểm $I(x_0, y_0)$ của $(d)$ và $(d')$. $J(x_1, y_1)$ là một điểm thuộc $(\Delta)$, khác $I$. Ta để ý phương trình sau:
$$(A'x_1 + B'y_1 + C')(Ax + By + C) = (Ax_1 + By_1 + C)(A'x + B'y + C'). \qquad (1)$$

Trước hết, từ cách chọn điểm $J$, ta suy ra $J \notin (d')$. Do đó $A'x_1 + B'y_1 + C' \ne 0$. Ta dễ dàng đưa phương trình $(1)$ về dạng $Ax + By + C = \lambda(A'x + B'y + C')$ bằng cách chia cả hai vế của $(1)$ cho $A'x_1 + B'y_1 + C'$ và đặt:
$$\lambda = \frac{Ax_1 + By_1 + C}{A'x_1 + B'y_1 + C'}.$$

Mặt khác, do $(d)$ cắt $(d')$ nên $AB' \ne A'B$, suy ra $(A - \lambda A')$ và $(B - \lambda B')$ không đồng thời bằng $0$. Từ đó dễ thấy $(1)$ là phương trình của một đường thẳng. Cuối cùng, dễ kiểm tra lại rằng đường thẳng ấy đi qua $I$ và $J$, nghĩa là trùng với $(\Delta)$ và ta có điều phải chứng minh.
