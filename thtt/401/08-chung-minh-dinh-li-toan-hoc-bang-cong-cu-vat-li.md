---
layout: thtt_article
title: "Chứng minh định lí toán học bằng công cụ vật lí"
slug: "08-chung-minh-dinh-li-toan-hoc-bang-cong-cu-vat-li"
section: "Bạn có biết?"
author: "Phan Thanh Quang (Theo Pour la Science, số 388 – tháng 2/2010)"
issue: 401
month: "11"
year: 2010
magazine_pages: "13"
pages: "13"
lang: vi
permalink: /thtt/401/08-chung-minh-dinh-li-toan-hoc-bang-cong-cu-vat-li/
---

Vật lí áp dụng kiến thức toán học để lượng hóa mối quan hệ giữa các đại lượng Vật lí. Ngược lại Vật lí minh họa các công thức Toán học.

Sau đây là hai trường hợp áp dụng các quy luật Vật lí để "chứng minh" các công thức trong "Định lí Pythagore", và "Định lí sin trong tam giác".

### 1. "Chứng minh" Định lí Pythagore

Cách chứng minh sau do *M. Levi* đề nghị:

Xét một cái hộp hình lăng trụ đứng có đáy tam giác vuông với độ dài các cạnh lần lượt là $a, b$ và $c$ ($c$ là cạnh huyền). Ta sẽ chứng minh $a^2 + b^2 = c^2$.

Đổ đầy nước vào hộp và đặt hộp nằm yên trên bàn. Hộp không trượt, không quay.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/figures/08-hinh-1.svg' | relative_url }}" alt="Hình 1 — Hộp hình lăng trụ đứng chứa nước và các lực áp suất">
  <figcaption>Hình 1</figcaption>
</figure>

Áp lực tác động lên mỗi vách hộp tương đương với một lực thẳng góc với vách đó tại tâm vách. Điều đó đúng với cả ba vách. Vì hộp không quay nên tổng momen của các lực tác dụng lên hộp đối với một trục quay bất kì nào đó đều bằng không.

Ở đây có ba lực tác dụng lên ba vách của hộp. Ta kí hiệu các lực này thứ tự là $\vec{F}_a, \vec{F}_b, \vec{F}_c$ tương ứng với vách các hình chữ nhật có các kích thước là $(a; h)$, $(b; h)$, $(c; h)$, trong đó $h$ là chiều cao của hộp. Gọi $p$ là áp suất của nước ở tại các điểm nằm trong mặt phẳng đi qua tâm lăng trụ và song song với đáy của lăng trụ đó. Ta có

$$F_a = p\cdot S_a = p\cdot a\cdot h; \quad F_b = p\cdot S_b = p\cdot b\cdot h; \quad F_c = p\cdot S_c = p\cdot c\cdot h.$$

Bây giờ ta hãy tính tổng momen của các lực $\vec{F}_a, \vec{F}_b, \vec{F}_c$ đối với trục quay đi qua một đỉnh của hộp và vuông góc với đáy hộp (ở hình 1, trục quay này đi qua điểm $P$). Như trên đã nói, tổng momen của các lực này bằng không, đồng thời từ hình 1 (phía dưới), ta có momen của các lực $\vec{F}_a, \vec{F}_b$ ngược chiều với momen của lực $\vec{F}_c$, nên

$$\frac{a}{2}(p\cdot a\cdot h) + \frac{b}{2}(p\cdot b\cdot h) - \frac{c}{2}(p\cdot c\cdot h) = 0.$$

Từ đây suy ra $a^2 + b^2 = c^2$ (đpcm).

### 2. "Chứng minh" Định lí sin trong tam giác

$$\frac{a}{\sin\alpha} = \frac{b}{\sin\beta} = \frac{c}{\sin\gamma}$$

Với $a, b, c$ là độ dài ba cạnh của tam giác, có số đo góc đối diện lần lượt là $\alpha, \beta, \gamma$.

Xét ba ống đựng nước, tiết diện không đổi, được xếp thành hình tam giác $ABC$ với ống $BC$ nằm ngang (xem hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/figures/08-hinh-2.svg' | relative_url }}" alt="Hình 2 — Ba ống nước xếp thành hình tam giác ABC">
  <figcaption>Hình 2</figcaption>
</figure>

Vì ống $BC$ đặt nằm ngang, nên áp suất $P_B$ ở $B$ và áp suất $P_C$ ở $C$ bằng nhau, do đó $P_B - P_A = P_C - P_A$.

Nhưng hiệu áp suất $P_C - P_A$ giữa $C$ và $A$ là tỉ lệ với độ cao của cột nước trên điểm $A$, tức là $b\sin\gamma$. Cũng như vậy, hiệu áp suất $P_B - P_A$ giữa $B$ và $A$ tỉ lệ với $c\sin\beta$, với cùng một hằng số tỉ lệ (phụ thuộc vào tiết diện ống và chất lỏng trong ống). Vì các hiệu đó bằng nhau nên $b\sin\gamma = c\sin\beta$ tức là $\dfrac{b}{\sin\beta} = \dfrac{c}{\sin\gamma}$.

Hệ thức $\dfrac{a}{\sin\alpha} = \dfrac{b}{\sin\beta}$ cũng được chứng minh tương tự bằng cách đặt ống $AB$ nằm ngang.
