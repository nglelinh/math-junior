---
layout: thtt_article
title: "Định lý Goormaghtigh và sự mở rộng của nó"
slug: 12-dinh-ly-goormaghtigh-va-su-mo-rong-cua-no
section: "Bạn đọc tìm tòi"
author: "Nguyễn Minh Hà (GV THPT chuyên ĐHSP Hà Nội)"
issue: 474
month: "12"
year: 2016
magazine_pages: "30–31"
pages: [32, 33]
lang: vi
permalink: /thtt/474/12-dinh-ly-goormaghtigh-va-su-mo-rong-cua-no/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/474/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Năm 1930, *René Goormaghtigh*, một kĩ sư điện người Pháp, đã đề xuất một định lí thú vị mang tên ông.

**Định lí 1.** *Cho tam giác $ABC$ và điểm $P$ khác $A, B, C$. Đường thẳng $\Delta$ đi qua $P$. Các điểm $A', B', C'$ theo thứ tự thuộc các đường thẳng $BC, CA, AB$ sao cho các đường thẳng $PA', PB', PC'$ theo thứ tự là ảnh đối xứng của các đường thẳng $PA, PB, PC$ qua $\Delta$. Khi đó ba điểm $A', B', C'$ thẳng hàng.*

Có nhiều cách chứng minh định lí 1, tuy nhiên cách chứng minh sau đây không những không phụ thuộc hình vẽ mà còn ngắn gọn nhất (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/474/figures/hinh-17-goormaghtigh-1.svg' | relative_url }}" alt="Hình 1 — Định lý Goormaghtigh">
  <figcaption>Hình 1</figcaption>
</figure>

Chú ý rằng phép đối xứng trục bảo toàn tỉ số kép và $A', B', C'$ theo thứ tự thuộc $BC, CA, AB$, ta có:

$$P(AA'B'C') = P(A'ABC) = A(A'PBC) = A(A'PC'B') = A(PA'B'C').$$

Vậy ba điểm $A', B', C'$ thẳng hàng.

Tác giả của phép chứng minh trên là bạn *Phạm Nam Khánh*, học sinh Trường THPT chuyên Hà Nội – Amsterdam.

Năm 2014, *Đào Thanh Oai*, lại một kĩ sư điện, và *Trần Quang Hùng*, giáo viên Trường THPT chuyên KHTN, ĐHQG Hà Nội, gần như cùng một lúc đã mở rộng định lí 1 như sau [2], [3].

**Định lí 2.** *Cho tam giác $ABC$ và điểm $P$ khác $A, B, C$. Các đường thẳng $\Delta$ và $\Delta'$ cắt nhau tại $P$. Các điểm $A', B', C'$ theo thứ tự thuộc các đường thẳng $BC, CA, AB$ sao cho $(PA, PA', \Delta, \Delta') = (PB, PB', \Delta, \Delta') = (PC, PC', \Delta, \Delta') = -1$. Khi đó ba điểm $A', B', C'$ thẳng hàng.*

Khi $\Delta \perp \Delta'$, định lí 2 chính là định lí 1.

Cũng năm 2014, định lí 2 đã được chứng minh bởi *Trần Hoàng Sơn*, học sinh Trường THPT chuyên ĐHSP Hà Nội [3].

Trong bài viết này, dựa trên ý tưởng của bạn *Phạm Nam Khánh*, tôi sẽ đưa ra một phép chứng minh khác cho định lí 2 khác với các phép chứng minh trong [3] và [4].

Trước hết ta cần có một bổ đề.

**Bổ đề.** Nếu các điểm $P, Q, A, A', B, B', C, C', D, D'$ cùng thuộc một đường thẳng sao cho $(AA'PQ) = (BB'PQ) = (CC'PQ) = (DD'PQ) = -1$ thì $(ABCD) = (A'B'C'D')$.

*Chứng minh.* Gọi $\Delta$ là đường thẳng chứa các điểm $P, Q, A, A', B, B', C, C', D, D'$. Không mất tính tổng quát giả sử $\Delta$ là một trục và các điểm $P, Q, A, A', B, B', C, C', D, D'$ theo thứ tự có tọa độ là $0, q, a, a', b, b', c, c', d, d'$.

Vì $(AA'PQ) = (BB'PQ) = (CC'PQ) = (DD'PQ) = -1$, nên:

$$\begin{cases} 2aa' = q(a + a') \\ 2bb' = q(b + b') \\ 2cc' = q(c + c') \\ 2dd' = q(d + d') \end{cases}$$

Do đó $\dfrac{1}{a} + \dfrac{1}{a'} = \dfrac{1}{b} + \dfrac{1}{b'} = \dfrac{1}{c} + \dfrac{1}{c'} = \dfrac{1}{d} + \dfrac{1}{d'}$.

Vậy:

$$\begin{cases} \dfrac{a - c}{ac} = -\dfrac{a' - c'}{a'c'} \\[6pt] \dfrac{b - c}{bc} = -\dfrac{b' - c'}{b'c'} \\[6pt] \dfrac{a - d}{ad} = -\dfrac{a' - d'}{a'd'} \\[6pt] \dfrac{b - d}{bd} = -\dfrac{b' - d'}{b'd'} \end{cases}$$

Chia vế cho vế đẳng thức thứ nhất và đẳng thức thứ hai, đẳng thức thứ ba và đẳng thức thứ tư, ta có:

$$\begin{cases} \dfrac{a - c}{b - c}\cdot\dfrac{b}{a} = \dfrac{a' - c'}{b' - c'}\cdot\dfrac{b'}{a'} \\[6pt] \dfrac{a - d}{b - d}\cdot\dfrac{b}{a} = \dfrac{a' - d'}{b' - d'}\cdot\dfrac{b'}{a'} \end{cases}$$

Chia vế với vế hai đẳng thức trên, ta có:

$$\frac{a - c}{b - c} : \frac{a - d}{b - d} = \frac{a' - c'}{b' - c'} : \frac{a' - d'}{b' - d'}.$$

Nói cách khác $(ABCD) = (A'B'C'D')$.

*Trở lại chứng minh định lí 2 (h.2).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/474/figures/hinh-18-goormaghtigh-2.svg' | relative_url }}" alt="Hình 2 — Mở rộng Định lý Goormaghtigh">
  <figcaption>Hình 2</figcaption>
</figure>

Vì $(PA, PA', \Delta, \Delta') = (PB, PB', \Delta, \Delta') = (PC, PC', \Delta, \Delta') = -1$ nên $(PA, PA', \Delta, \Delta') = (PA', PA, \Delta, \Delta') = (PB', PB, \Delta, \Delta') = (PC', PC, \Delta, \Delta') = -1$.

Từ đó, theo bổ đề trên, chú ý rằng phép chiếu xuyên tâm bảo toàn tỉ số kép và $A', B', C'$ theo thứ tự thuộc $BC, CA, AB$, suy ra:

$$P(AA'B'C') = P(A'ABC) = A(A'PBC) = A(A'PC'B') = A(PA'B'C').$$

Vậy ba điểm $A', B', C'$ thẳng hàng.

## Tài liệu tham khảo

1. R. Goormaghtigh, *Sur une generalization du theorem de Noyer, Droz-Farny et Neuberg*, Mathesis 44 (1930).
2. T. O. Dao, *Message Advanced Plane Geometry 1271*, April 26th, 2014.
3. Q. H. Tran, *Generalization of Droz Farny line*, HUS High School for Gifted Student, pp. 1–5.
4. H. S. Tran, *A synthetic of Dao's generalization of Goormaghtigh's theorem*, Global Journal of Advanced Research on Classical and Modern Geometries, Vol. 3, Issue 2 (2014), pp. 125–129.
